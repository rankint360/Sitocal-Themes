import importlib.util,tempfile,unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('build_pages',Path(__file__).with_name('build_pages.py'))
builder=importlib.util.module_from_spec(spec);spec.loader.exec_module(builder)
class AssetValidation(unittest.TestCase):
 def test_missing_css_background_is_rejected(self):
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);(root/'assets').mkdir();(root/'assets/style.css').write_text('body{background:url("missing.jpg")}')
   with self.assertRaisesRegex(ValueError,'Missing CSS assets'):builder.validate_assets(root)
 def test_local_fragments_and_data_svg_are_supported(self):
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);(root/'assets').mkdir();(root/'assets/photo.jpg').write_bytes(b'fixture')
   (root/'assets/style.css').write_text('a{background:url(photo.jpg)}b{filter:url(#shadow)}c{background:url("data:image/svg+xml,%3Csvg%3Eurl(%23n)%3C/svg%3E")}')
   self.assertEqual(builder.validate_assets(root),2)
if __name__=='__main__':unittest.main()
