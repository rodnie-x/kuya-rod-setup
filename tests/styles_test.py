import asyncio
import json
import unittest
from pathlib import Path
from unittest.mock import patch
import gateway as g

demo = json.loads(Path("barangay/bridge.json").read_text())
styles = ["sunlight_25d", "classic_3d"]


class Styles(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.object(g.subprocess, "run", side_effect=AssertionError))
        self.enterContext(patch.object(g, "last", -100))
        self.api = self.enterContext(patch.object(g, "api", return_value={"workflow_runs": []}))

    def test_discovery(self):
        tools = {t.name: t.inputSchema for t in asyncio.run(g.app.list_tools())}
        self.assertIn("render_status", tools)
        for name in ("bridge_test", "public_render"):
            self.assertEqual(tools[name]["properties"]["style"]["enum"], styles)
            self.assertNotIn("style", tools[name].get("required", []))
        self.assertEqual(g.list_styles(), dict(default=styles[0], styles=styles))
        self.api.assert_not_called()

    def test_reject(self):
        for value in (None, False, 1, [], {}, "", "Classic", "other"):
            with self.assertRaisesRegex(ValueError, "style"):
                g.bridge_test(value)
            with self.assertRaisesRegex(ValueError, "style"):
                g.validate(dict(demo, style=value))
        with self.assertRaisesRegex(ValueError, "beside"):
            g.public_render(dict(demo, style=styles[1]), True)
        with self.assertRaisesRegex(ValueError, "approval"):
            g.public_render(demo, style=styles[1])
        self.api.assert_not_called()

    def test_dispatch(self):
        for call in (g.bridge_test, lambda **kw: g.public_render(demo, True, **kw)):
            for kw in ({}, {"style": styles[0]}, {"style": styles[1]}):
                g.last = -100
                call(**kw)
                plan = json.loads(self.api.call_args.args[1]["inputs"]["plan"])
                self.assertEqual(g.validate(plan), dict(demo, **kw) if kw.get("style")==styles[1] else demo)
                with self.assertRaisesRegex(ValueError, "Wait"):
                    call(**kw)
