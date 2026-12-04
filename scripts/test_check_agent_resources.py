import tempfile
from pathlib import Path
import unittest

import check_agent_resources as check


class AgentResourceChecks(unittest.TestCase):
    def test_duplicate_heading_fragments(self):
        text = '# Title\n## Same heading\n## Same heading\n```html\n# ignored\n```\n'
        self.assertEqual(check.anchors(text), {'title', 'same-heading', 'same-heading-1'})

    def test_encoded_file_fragment_and_missing_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'A file.md').write_text('# Page title\n')
            good = '[x](A%20file.md#page-title)'
            self.assertEqual(check.check_links(root, 'source.md', good), [])
            self.assertTrue(check.check_links(root, 'source.md', '[x](A%20file.md#missing)'))
            self.assertTrue(check.check_links(root, 'source.md', '[x](missing.md)'))

    def test_unknown_and_missing_routing_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'POURS-interaction-acceptance.md').write_text('FT-01 FT-02')
            (root / 'Fair_Trade_Outcome_Led_QA_Matrix.md').write_text('FTQA-01-01')
            errors = check.check_references(root, 'FT-01 FT-99 FTQA-01-02')
            self.assertIn('Unknown FT ID: FT-99', errors)
            self.assertIn('Unknown FTQA ID: FTQA-01-02', errors)
            self.assertIn('Unrouted FT ID: FT-02', errors)

    def test_unclosed_fence(self):
        self.assertTrue(check.check_links(Path('.').resolve(), 'source.md', '```yaml\na: 1\n'))


if __name__ == '__main__':
    unittest.main()
