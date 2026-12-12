"""Non-Windows dry-run stubs for the Windows-only proctoring calls.

On macOS/Linux ``SetWindowDisplayAffinity``, foreground-window polling,
hotkey hooks, the PrecisionTouchPad registry lock, and the Win32 process
sweeper must log a warning and no-op instead of crashing, so contributors
can import and exercise the UI/AI pipeline. Windows behaviour is covered
by the existing suites and is unchanged.
"""

import sys
import unittest
from unittest.mock import MagicMock

import app_bridge
import guard
import main

IS_WINDOWS = sys.platform == "win32"
skip_non_windows = unittest.skipIf(IS_WINDOWS, "Windows-only stub assertions")


@skip_non_windows
class TestCaptureGuardStub(unittest.TestCase):
    def test_guard_is_disabled_and_noop(self):
        self.assertFalse(guard.IS_WINDOWS)
        self.assertIsNone(guard.user32)
        with self.assertLogs("focusflow.guard", level="WARNING") as logs:
            capture_guard = guard.CaptureGuard()
        self.assertTrue(any("disabled" in line for line in logs.output))

        capture_guard.protect_window(42)
        capture_guard.start()
        # Stubbed start must not spawn the re-application thread.
        self.assertFalse(capture_guard._running)
        self.assertIsNone(capture_guard._thread)
        capture_guard.unprotect_window(42)
        capture_guard.protect_all_tk_windows(object())
        capture_guard.stop()


@skip_non_windows
class TestFocusLockStub(unittest.TestCase):
    def test_lock_unlock_are_noops(self):
        lock = main.FocusLock()
        with self.assertLogs("focusflow", level="WARNING"):
            lock.lock()
        self.assertFalse(lock.locked)
        with self.assertLogs("focusflow", level="WARNING"):
            lock.unlock()
        self.assertFalse(lock.locked)
        self.assertEqual(lock.hotkeys, [])


@skip_non_windows
class TestTouchpadLockStub(unittest.TestCase):
    def test_lock_unlock_are_noops(self):
        lock = main.TouchpadLock()
        with self.assertLogs("focusflow", level="WARNING"):
            lock.lock()
        self.assertEqual(lock.saved_settings, {})
        with self.assertLogs("focusflow", level="WARNING"):
            lock.unlock()


@skip_non_windows
class TestFocusFlowAppStubHelpers(unittest.TestCase):
    def _bare_app(self):
        app = object.__new__(main.FocusFlowApp)
        app.session_features = {"app_sweeper": True, "foreground_guard": True}
        app.session_active = True
        app.session_mode = "strict"
        return app

    def test_window_lookup_and_process_name_return_none(self):
        app = self._bare_app()
        self.assertIsNone(app._find_webview_hwnd())
        self.assertIsNone(app._get_process_name_by_hwnd(123))

    def test_foreground_guard_loop_and_sweeper_return(self):
        app = self._bare_app()
        with self.assertLogs("focusflow", level="WARNING"):
            app._focus_guard_loop()
        with self.assertLogs("focusflow", level="WARNING"):
            app._close_unallowed_apps()


@skip_non_windows
class TestAppBridgeStub(unittest.TestCase):
    def test_spotify_action_is_stubbed(self):
        api = app_bridge.FocusFlowAPI(MagicMock())
        with self.assertLogs("focusflow.bridge", level="WARNING"):
            self.assertFalse(api.spotify_action("play_pause"))


class TestPlatformFlagConsistency(unittest.TestCase):
    def test_is_windows_matches_sys_platform(self):
        self.assertEqual(guard.IS_WINDOWS, IS_WINDOWS)
        self.assertEqual(main.IS_WINDOWS, IS_WINDOWS)
        self.assertEqual(app_bridge.IS_WINDOWS, IS_WINDOWS)


if __name__ == "__main__":
    unittest.main()
