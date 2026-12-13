#!/usr/bin/env python3
"""Regression & self-audit test suite for llms-txt-geo-skill."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CLI_SCRIPT = REPO_ROOT / "scripts" / "llms_geo.py"


class LlmsGeoSkillTests(unittest.TestCase):
    def _run_cli(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(CLI_SCRIPT), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )

    def _create_sample_site(self, root: Path) -> None:
        (root / "robots.txt").write_text(
            "User-agent: *\nAllow: /\n\nUser-agent: OAI-SearchBot\nDisallow: /\n",
            encoding="utf-8",
        )
        (root / "index.html").write_text(
            "<!doctype html><html><head>"
            "<title>SampleTool - Fast Static Docs</title>"
            "<meta name='description' content='SampleTool builds fast static documentation.' />"
            "<script type='application/ld+json'>{\"@context\":\"https://schema.org\",\"@type\":\"WebSite\",\"name\":\"SampleTool\",\"url\":\"https://sample.example.dev/\"}</script>"
            "</head><body>"
            "<div class='sidebar'>Menu Home Docs API</div>"
            "<main><h1>SampleTool</h1><time datetime='2026-12-09'>Dec 9, 2026</time>"
            "<h2>Overview</h2><p>SampleTool converts clean Markdown into accessible static HTML pages with zero runtime overhead.</p>"
            "<h2>Quickstart</h2><p>Install SampleTool locally and generate docs in under a minute.</p></main>"
            "<div class='cookie-banner'>Accept cookies</div>"
            "</body></html>",
            encoding="utf-8",
        )

    def test_skill_md_and_license_present(self) -> None:
        self.assertTrue((REPO_ROOT / "LICENSE").is_file())
        md = (REPO_ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(md.startswith("---"))
        self.assertIn("name: llms-txt-geo-skill", md)
        self.assertIn("description:", md)

    def test_demo_command_passes(self) -> None:
        proc = self._run_cli("--demo")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("100/100", proc.stdout)
        self.assertIn("Base URL: https://demo-docs.example.dev/", proc.stdout)

    def test_fix_generates_v21_llms_and_companions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._create_sample_site(root)
            proc = self._run_cli(
                "--root",
                str(root),
                "--base-url",
                "https://sample.example.dev",
                "--fix",
                "--full",
                "--md-companions",
                "--json",
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            data = json.loads(proc.stdout)
            self.assertGreaterEqual(data["after_scores"]["overall"], 95)
            self.assertEqual(data["after"]["summary"]["fail"], 0)

            llms_bytes = (root / "llms.txt").read_bytes()
            self.assertFalse(llms_bytes.startswith(b"\xef\xbb\xbf"))
            llms_text = llms_bytes.decode("utf-8")
            self.assertIn("Base URL: https://sample.example.dev/", llms_text)
            self.assertNotIn("## Optional", llms_text)
            self.assertTrue((root / "llms-full.txt").is_file())
            self.assertTrue((root / "index.md").is_file())

            html_after = (root / "index.html").read_text(encoding="utf-8")
            self.assertIn('rel="describedby"', html_after)
            self.assertIn('type="text/markdown"', html_after)

    def test_utf8_bom_and_legacy_optional_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._create_sample_site(root)
            (root / "llms.txt").write_bytes(
                b"\xef\xbb\xbf# SampleTool\n\n> Summary\n\n## Optional\n- [Home](index.html)\n"
            )
            proc = self._run_cli("--root", str(root), "--base-url", "https://sample.example.dev", "--json")
            self.assertEqual(proc.returncode, 0, proc.stderr)
            report = json.loads(proc.stdout)
            checks = {c["id"]: c for c in report["checks"]}
            self.assertEqual(checks["LLMS_TXT_NO_BOM"]["status"], "FAIL")
            self.assertEqual(checks["LLMS_TXT_NO_LEGACY_OPTIONAL"]["status"], "WARN")

    def test_publisher_policy_allows_search_blocks_training(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._create_sample_site(root)
            proc = self._run_cli(
                "--root",
                str(root),
                "--base-url",
                "https://sample.example.dev",
                "--fix",
                "--policy",
                "publisher",
                "--json",
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            robots = (root / "robots.txt").read_text(encoding="utf-8")
            self.assertIn("Content-Signal: ai-train=no, search=yes, ai-input=yes", robots)
            self.assertIn("User-agent: OAI-SearchBot\nAllow: /", robots)
            self.assertIn("User-agent: GPTBot\nDisallow: /", robots)

    def test_fail_under_exit_code_on_missing_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.html").write_text(
                "<!doctype html><html><head><title>Empty SPA</title></head><body><div id='root'></div></body></html>",
                encoding="utf-8",
            )
            proc = self._run_cli("--root", str(root), "--fail-under", "90")
            self.assertEqual(proc.returncode, 1)

    def test_docs_showcase_self_audit_passes(self) -> None:
        docs_dir = REPO_ROOT / "docs"
        proc = self._run_cli(
            "--root",
            str(docs_dir),
            "--base-url",
            "https://waterdolphinkiller.github.io/llms-txt-geo-skill",
            "--json",
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        report = json.loads(proc.stdout)
        self.assertEqual(report["summary"]["fail"], 0, [c for c in report["checks"] if c["status"] == "FAIL"])
        self.assertGreaterEqual(report["score"], 95, report["checks"])


if __name__ == "__main__":
    unittest.main()
