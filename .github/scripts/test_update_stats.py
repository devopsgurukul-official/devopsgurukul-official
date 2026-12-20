import unittest

from update_stats import END, START, USERNAME, summarize_stats, update_readme


class ProfileStatsTests(unittest.TestCase):
    def test_only_owned_public_repositories_are_counted_across_pages(self):
        def repository(owner, private, stars, forks):
            return {
                "owner": {"login": owner},
                "private": private,
                "stargazers_count": stars,
                "forks_count": forks,
            }

        pages = [
            [
                repository(USERNAME, False, 3, 2),
                repository(USERNAME, True, 99, 99),
            ],
            [
                repository(USERNAME, False, 5, 1),
                repository("another-account", False, 50, 50),
            ],
        ]
        stats = summarize_stats({"login": USERNAME, "followers": 7}, pages)
        content = f"Introduction\n{START}\nstale statistics\n{END}\nContact links"
        updated = update_readme(content, stats, "2026-12-20")

        self.assertIn("| 2 | 7 | 8 | 3 |", updated)
        self.assertNotIn("stale statistics", updated)
        self.assertTrue(updated.startswith(f"Introduction\n{START}"))
        self.assertTrue(updated.endswith(f"{END}\nContact links"))

    def test_invalid_markers_fail_without_replacing_the_readme(self):
        stats = {"repositories": 2, "followers": 0, "stars": 0, "forks": 0}
        for content in ("No markers", f"{START}{START}{END}", f"{END}{START}"):
            with self.subTest(content=content):
                with self.assertRaises(ValueError):
                    update_readme(content, stats, "2026-12-20")


if __name__ == "__main__":
    unittest.main()
