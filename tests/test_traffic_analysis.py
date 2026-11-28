import unittest
from traffic_analysis import analyze_events

class TrafficAnalysisTests(unittest.TestCase):
    def setUp(self):
        self.events = [
            {"timestamp": "2026-01-01T09:00:00", "session_id": "s1", "page": "/", "event_type": "pageview", "source": "search", "_date": "2026-01-01"},
            {"timestamp": "2026-01-01T09:01:00", "session_id": "s1", "page": "/shop", "event_type": "pageview", "source": "search", "_date": "2026-01-01"},
            {"timestamp": "2026-01-01T09:02:00", "session_id": "s2", "page": "/", "event_type": "click", "source": "direct", "_date": "2026-01-01"},
        ]

    def test_core_kpis(self):
        result = analyze_events(self.events)
        self.assertEqual(result["total_events"], 3)
        self.assertEqual(result["unique_sessions"], 2)
        self.assertEqual(result["pageviews"], 2)
        self.assertEqual(result["clicks"], 1)
        self.assertEqual(result["click_through_rate_percent"], 50.0)

    def test_source_counts(self):
        result = analyze_events(self.events)
        self.assertEqual(result["traffic_by_source"], {"search": 2, "direct": 1})

if __name__ == "__main__":
    unittest.main()
