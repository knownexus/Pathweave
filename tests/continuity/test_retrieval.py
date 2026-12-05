"""Offline local adapter configuration and retrieval metric regressions."""
import json
from pathlib import Path
import tempfile
import unittest

from pathweave_runtime.local_embedding import model_fingerprint
from pathweave_runtime.retrieval_eval import score_hits


class RetrievalTests(unittest.TestCase):
    def test_known_anchor_metrics_and_window(self):
        a={"path":"p","locator":"a","blob":"x","byte_start":10,"byte_end":20}
        b={"path":"p","locator":"b","blob":"x","byte_start":30,"byte_end":40}
        distractor={"path":"p","locator":"a","blob":"y"}
        hit={**b,"chunk_byte_start":25,"chunk_byte_end":45}
        result=score_hits([distractor,hit],[a,b],2)
        self.assertEqual(result["first_rank"],2)
        self.assertEqual(result["reciprocal_rank"],0.5)
        self.assertEqual(result["known_anchor_recall"],0.5)
        self.assertEqual(result["exact_vector_windows_containing_anchor"],1)
        self.assertFalse(score_hits([distractor,hit],[a,b],1)["hit"])
        with self.assertRaisesRegex(ValueError,"duplicate"):
            score_hits([hit,hit],[a,b],2)

    def test_model_fingerprint_binds_local_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            with self.assertRaises(ValueError):
                model_fingerprint(root)
            (root/"config.json").write_text("{}")
            (root/"model.safetensors").write_bytes(b"fixture")
            first=model_fingerprint(root)
            self.assertEqual(first,model_fingerprint(root))
            (root/"model.safetensors").write_bytes(b"changed")
            self.assertNotEqual(first,model_fingerprint(root))


if __name__=="__main__":
    unittest.main()
