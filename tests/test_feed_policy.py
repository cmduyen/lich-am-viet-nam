from pathlib import Path
import re
import tempfile
import unittest

from icalendar import Calendar

from src.ics_generator import LunarCalendarGenerator
from src.user_config import CalendarOptions


ALLOWED_COMPONENTS = {'VCALENDAR', 'VEVENT'}
ALLOWED_CAL_PROPS = {
    'PRODID',
    'VERSION',
    'CALSCALE',
    'METHOD',
    'X-WR-CALNAME',
    'X-WR-CALDESC',
    'X-WR-TIMEZONE',
    'X-APPLE-CALENDAR-COLOR',
}
ALLOWED_EVENT_PROPS = {
    'UID',
    'SUMMARY',
    'DESCRIPTION',
    'DTSTART',
    'DTEND',
    'DTSTAMP',
    'LAST-MODIFIED',
    'SEQUENCE',
    'CREATED',
    'TRANSP',
    'COLOR',
    'X-LUNAR-COLOR',
    'X-MICROSOFT-CDO-IMPORTANCE',
}
FORBIDDEN_PROPS = {'VALARM', 'ATTACH', 'URL', 'ORGANIZER', 'ATTENDEE', 'X-ALT-DESC'}
SUSPICIOUS_TEXT_RE = re.compile(r'(https?://|mailto:|webcal:)', re.IGNORECASE)
PUBLIC_FEEDS = (
    'viet_lunar_latest.ics',
    'viet_lunar_en_latest.ics',
    'viet_lunar_minimal_latest.ics',
    'viet_lunar_en_minimal_latest.ics',
)


class FeedPolicyTests(unittest.TestCase):
    def _assert_feed_safe(self, path: Path) -> None:
        raw = path.read_bytes()
        cal = Calendar.from_ical(raw)

        for key in cal.keys():
            self.assertIn(key.upper(), ALLOWED_CAL_PROPS, f'{path.name}: unexpected VCALENDAR property {key}')

        events = list(cal.walk('VEVENT'))
        self.assertGreater(len(events), 0, f'{path.name}: feed must contain events')

        for comp in cal.walk():
            self.assertIn(comp.name.upper(), ALLOWED_COMPONENTS, f'{path.name}: forbidden component {comp.name}')

        for ev in events:
            keys = {k.upper() for k in ev.keys()}
            self.assertTrue(keys.issubset(ALLOWED_EVENT_PROPS), f'{path.name}: unexpected VEVENT props {keys - ALLOWED_EVENT_PROPS}')
            self.assertFalse(keys & FORBIDDEN_PROPS, f'{path.name}: forbidden VEVENT props {keys & FORBIDDEN_PROPS}')

            uid = str(ev['uid'])
            self.assertTrue(uid.endswith('@cmduyeen'), f'{path.name}: unexpected UID domain {uid}')

            # All-day DATE events only (no time component)
            dtstart = ev.decoded('dtstart')
            dtend = ev.decoded('dtend')
            self.assertEqual(type(dtstart).__name__, 'date', f'{path.name}: DTSTART must be DATE')
            self.assertEqual(type(dtend).__name__, 'date', f'{path.name}: DTEND must be DATE')

            for field in ('summary', 'description'):
                if field in ev:
                    text = str(ev[field])
                    self.assertIsNone(
                        SUSPICIOUS_TEXT_RE.search(text),
                        f'{path.name}: suspicious URI in {field}: {text}',
                    )

    def test_public_feeds_comply_with_security_allowlist(self):
        out = Path('output')
        for name in PUBLIC_FEEDS:
            feed = out / name
            self.assertTrue(feed.exists(), f'Missing public feed: {feed}')
            self._assert_feed_safe(feed)

    def test_reproducible_build_is_byte_identical(self):
        gen = LunarCalendarGenerator()
        opts = CalendarOptions(language='vi')
        bytes_a = gen.generate_range(2026, 2027, opts).to_ical()
        bytes_b = gen.generate_range(2026, 2027, opts).to_ical()
        self.assertEqual(bytes_a, bytes_b, 'generate_range output is not byte-identical across runs')
