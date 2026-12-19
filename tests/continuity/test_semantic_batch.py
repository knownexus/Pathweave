"""Offline semantic benchmark and durable batch regression tests."""
import json
from pathlib import Path
import tempfile
import unittest

from pathweave_runtime.semantic_batch import BatchJournal
from pathweave_runtime.semantic_eval import CASES, prepare_eval, score
from pathweave_runtime.semantic_review import dispatch_requests

GOLD={"EVAL-"+c["id"]:c for c in CASES}


def fixture(purpose,prompt):
    p=json.loads(prompt)
    ident=p["candidate"]["candidate_id"]
    case=GOLD[ident]
    if purpose=="extract_history":
        return json.dumps({"candidate_id":ident,"disposition":"propose" if case["gold"] else "abstain",
                           "confidence":"high","rationale":"Synthetic fixture replay","annotations":case["gold"]})
    return json.dumps({"candidate_id":ident,"assessments":[
        {"index":i,"verdict":v,"rationale":"Synthetic fixture replay"}
        for i,v in enumerate(case["verdicts"])]})


class SemanticBatchTests(unittest.TestCase):
    def test_resume_skips_completed_requests(self):
        packets=prepare_eval()
        packet=packets["extract"]
        calls=[]
        def interrupted(purpose,prompt):
            calls.append(prompt)
            if len(calls)==3:
                raise RuntimeError("simulated provider interruption")
            return fixture(purpose,prompt)
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"journal.sqlite"
            with BatchJournal(path) as j:
                ident=j.register(packet,"fixture-extractor")
                with self.assertRaisesRegex(RuntimeError,"interruption"):
                    j.run(ident,interrupted)
                self.assertEqual(j.status(ident)["completed"],2)
                with self.assertRaisesRegex(ValueError,"incomplete"):
                    j.export(ident)
            with BatchJournal(path) as j:
                self.assertEqual(j.register(packet,"fixture-extractor"),ident)
                completed_prompts=set(calls[:2])
                def resumed(purpose,prompt):
                    self.assertNotIn(prompt,completed_prompts)
                    return fixture(purpose,prompt)
                self.assertTrue(j.run(ident,resumed)["complete"])
                result=j.export(ident)
                self.assertEqual(result,dispatch_requests(packet,fixture,"fixture-extractor"))
                self.assertTrue(j.run(ident,lambda *_: self.fail("already finished"))["complete"])
                self.assertNotEqual(j.register(packet,"different-model"),ident)

    def test_offline_response_idempotence_and_binding(self):
        packet=prepare_eval()["critic"]
        with tempfile.TemporaryDirectory() as tmp:
            with BatchJournal(Path(tmp)/"journal.sqlite") as j:
                ident=j.register(packet,"fixture-critic")
                req=j.missing(ident,1)["requests"][0]
                value=fixture(req["purpose"],req["prompt"])
                with self.assertRaisesRegex(ValueError,"binding"):
                    j.record(ident,req["request_id"],"wrong",value)
                self.assertTrue(j.record(ident,req["request_id"],req["prompt_digest"],value))
                self.assertFalse(j.record(ident,req["request_id"],req["prompt_digest"],value))
                altered=json.loads(value)
                altered["assessments"][0]["rationale"]="Different"
                with self.assertRaisesRegex(ValueError,"differs"):
                    j.record(ident,req["request_id"],req["prompt_digest"],json.dumps(altered))
                self.assertEqual(j.status(ident)["completed"],1)

    def test_benchmark_gold_replay_and_negative_controls(self):
        p=prepare_eval()
        a=dispatch_requests(p["extract"],fixture,"fixture-extract")
        b=dispatch_requests(p["critic"],fixture,"fixture-critic")
        r=score(a,b)
        self.assertEqual(r["exact_annotation_precision"],1)
        self.assertEqual(r["exact_annotation_recall"],1)
        self.assertEqual(r["correct_abstention_rate"],1)
        self.assertEqual(r["critic_accuracy"],1)
        def always_abstain(purpose,prompt):
            c=json.loads(prompt)["candidate"]["candidate_id"]
            return json.dumps({"candidate_id":c,"disposition":"abstain","confidence":"low",
                               "rationale":"Control","annotations":[]})
        r=score(dispatch_requests(p["extract"],always_abstain,"abstain-control"),b)
        self.assertEqual(r["exact_annotation_recall"],0)
        self.assertIsNone(r["exact_annotation_precision"])
        self.assertEqual(r["correct_abstention_rate"],1)
        def invalid(*args):
            return "not JSON"
        r=score(dispatch_requests(p["extract"],invalid,"invalid-control"),b)
        self.assertEqual(r["invalid_extraction_cases"],len(CASES))
        self.assertEqual(r["exact_annotation_recall"],0)


if __name__=="__main__":
    unittest.main()
