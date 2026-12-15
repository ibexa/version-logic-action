import unittest

from main import VersionLogicError, get_previous_tag


class GetPreviousTagTest(unittest.TestCase):
    def assertPrevious(self, expected, current, previous_full=None):
        self.assertEqual(
            expected,
            get_previous_tag(current, previous_full),
            f"{current} / {previous_full!r}",
        )

    def test_patch(self):
        self.assertPrevious("v2.2.3", "v2.2.4")
        self.assertPrevious("v5.0.11", "v5.0.12", "v5.0.11")

    def test_minor(self):
        self.assertPrevious("v2.2.0", "v2.3.0")
        self.assertPrevious("v5.0.0", "v5.1.0", "v5.0.11")

    def test_major_without_previous_full_release(self):
        self.assertPrevious("v1.0.0", "v2.0.0")
        self.assertPrevious("v5.0.0", "v6.0.0", "")
        self.assertPrevious("v5.0.0", "v6.0.0", "null")

    def test_major_uses_latest_full_release_of_earlier_major(self):
        self.assertPrevious("v5.0.11", "v6.0.0", "v5.0.11")
        self.assertPrevious("v4.6.33", "v5.0.0", "v4.6.33")

    def test_first_prerelease_of_major(self):
        self.assertPrevious("v5.0.11", "v6.0.0-beta1", "v5.0.11")
        self.assertPrevious("v5.0.11", "v6.0.0-alpha1", "v5.0.11")
        self.assertPrevious("v3.3.9", "v4.0.0-alpha1", "v3.3.9")
        self.assertPrevious("v4.6.20", "v5.0.0-beta1")

    def test_first_prerelease_of_major_requires_previous_full_release(self):
        for previous_full in (None, "", "null", "v6.0.1"):
            with self.assertRaisesRegex(
                VersionLogicError, "first pre-release of a new major"
            ):
                get_previous_tag("v6.0.0-beta1", previous_full)

    def test_first_prerelease_of_minor(self):
        self.assertPrevious("v3.2.0", "v3.3.0-beta1")
        self.assertPrevious("v5.0.0", "v5.1.0-beta1", "v5.0.11")

    def test_first_prerelease_of_patch(self):
        self.assertPrevious("v2.2.3", "v2.2.4-beta1")

    def test_next_prereleases(self):
        self.assertPrevious("v2.2.4-beta1", "v2.2.4-beta2")
        self.assertPrevious("v2.2.4-beta1", "v2.2.4-rc1")
        self.assertPrevious("v2.2.4-rc1", "v2.2.4-rc2")
        self.assertPrevious("v6.0.0-beta1", "v6.0.0-rc1", "v5.0.11")
        self.assertPrevious("v6.0.0-rc1", "v6.0.0-rc2", "v5.0.11")


if __name__ == "__main__":
    unittest.main()
