import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import ModuleType, SimpleNamespace
import sys
import unittest
from unittest.mock import Mock, patch

spec = importlib.util.spec_from_file_location('fair_sync', Path(__file__).parents[1] / 'scripts' / 'sync_huggingface.py')
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)


class SyncChecks(unittest.TestCase):
    def test_code_fences_do_not_create_sections_and_text_is_preserved(self):
        source = '# Guide\n\n## Example\n````markdown\n### Not a heading\n```\n````\n### Verify\nCheck.\n'
        docs, chunks = sync.make_records(['guide.md'], {'guide.md': source}, 'abc', '2026-12-04')
        self.assertEqual(docs[0]['text'], source)
        self.assertEqual([row['title'] for row in chunks], ['Guide', 'Example', 'Verify'])
        lines = source.splitlines(keepends=True)
        for row in chunks:
            self.assertEqual(row['text'], ''.join(lines[row['source_start_line']-1:row['source_end_line']]))
        self.assertIn('### Not a heading', chunks[1]['text'])

    def test_unclosed_fence_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Unbalanced'):
            sync.make_records(['guide.md'], {'guide.md': '# Title\n```html\n<p>\n'}, 'a', '2026-12-04')

    def test_fixed_destination_rejects_before_network(self):
        with patch.object(sync, 'verify_public_source') as verify:
            with self.assertRaisesRegex(ValueError, 'fixed'):
                sync.publish(Path('.'), 'GarethFW/other', 'hf_example')
            with self.assertRaisesRegex(ValueError, 'HF_TOKEN'):
                sync.publish(Path('.'), sync.TARGET, '')
            verify.assert_not_called()

    def test_unknown_managed_files_are_never_overwritten_and_noop(self):
        class Missing(Exception):
            pass
        hub = ModuleType('huggingface_hub')
        errors = ModuleType('huggingface_hub.errors')
        errors.EntryNotFoundError = Missing
        api = Mock()
        api.repo_info.return_value = SimpleNamespace(sha='previous-head')
        hub.HfApi = Mock(return_value=api)
        hub.CommitOperationAdd = SimpleNamespace
        with TemporaryDirectory() as temp:
            folder = Path(temp) / 'export'; folder.mkdir()
            for n in sync.MANAGED:
                (folder / n).write_text(json.dumps({'source_repository': sync.SOURCE}) if n == 'provenance.json' else n)
            def fake_build(out, target):
                for name in sync.MANAGED:
                    (out / name).write_bytes((folder / name).read_bytes())
                return {}, 'source-sha'
            unknown = Path(temp) / 'unknown'; unknown.write_text('Existing dataset card')
            def unsafe_download(**kwargs):
                if kwargs['filename'] == 'README.md':
                    return unknown
                raise Missing()
            hub.hf_hub_download = unsafe_download
            with patch.dict(sys.modules, {'huggingface_hub': hub, 'huggingface_hub.errors': errors}), patch.object(sync, 'verify_public_source'), patch.object(sync, 'build', fake_build):
                with self.assertRaisesRegex(ValueError, 'need review'):
                    sync.publish(folder, sync.TARGET, 'hf_example')
                api.create_commit.assert_not_called()
                starter = Path(temp) / 'starter'; starter.write_text('---\nlicense: mit\n---\n')
                def starter_download(**kwargs):
                    if kwargs['filename'] == 'README.md':
                        return starter
                    raise Missing()
                hub.hf_hub_download = starter_download
                self.assertIn('Updated 7 managed files', sync.publish(folder, sync.TARGET, 'hf_example'))
                call = api.create_commit.call_args.kwargs
                self.assertEqual(call['parent_commit'], 'previous-head')
                self.assertEqual({op.path_in_repo for op in call['operations']}, set(sync.MANAGED))
                api.create_commit.reset_mock()
                hub.hf_hub_download = lambda **kwargs: folder / kwargs['filename']
                self.assertIn('already up to date', sync.publish(folder, sync.TARGET, 'hf_example'))
                api.create_commit.assert_not_called()
                (folder / 'provenance.json').write_text(json.dumps({'source_repository': 'other/repo'}))
                with self.assertRaisesRegex(ValueError, 'does not identify'):
                    sync.publish(folder, sync.TARGET, 'hf_example')
                api.create_commit.assert_not_called()


if __name__ == '__main__':
    unittest.main()
