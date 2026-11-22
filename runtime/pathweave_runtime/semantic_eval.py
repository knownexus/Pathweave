"""Synthetic semantic extraction/critic benchmark; not a canon or quality claim.

Scores exact structured payloads, not arbitrary natural-language equivalence.
Model calls are host-injected or offline; never run a remote API by default.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path

from .annotation_review import digest, _write_private
from .semantic_review import (EXTRACT_RULES, CRITIC_RULES, FIELDS, MODES, _packet,
    _request, _requests, _check_packet, _parse, _parse_prompt, _validate_proposal,
    _validate_critique, _object, _string)

ENTITIES=[{"entity_id":i,"name":i.title(),"independent_personhood":True}
          for i in ("ALIX","BEA","CY")]
EVENTS=[{"node_id":i,"title":title,"kind":"milestone"} for i,title in
        (("EVT-START","Start"),("EVT-CHANGE","Change"),("EVT-END","End"))]


def assertion(value):
    return {"kind":"assertion","record":{"assertion_id":"GOLD-LEVEL","subject":"ALIX",
            "predicate":"level","value":value,"valid_from":"EVT-CHANGE",
            "valid_until":None,"end_kind":"unknown"}}


def knowledge(state,belief=None):
    row={"transition_id":"GOLD-K","holder_id":"BEA","fact_key":"alix-origin",
         "proposition":"Alix's origin","event_id":"EVT-CHANGE","mode":"disclosure" if state=="KNOWN" else "inference",
         "state":state}
    if belief is not None:
        row["belief"]=belief
    if state=="KNOWN":
        row["communicator_id"]="ALIX"
    return {"kind":"transition","record":row}


def edge(a,b):
    return {"kind":"edge","record":{"earlier_id":a,"later_id":b}}


# Control the vocabulary to make exact structured scoring meaningful.
# These are public synthetic development cases, not a blind holdout.
CASES=[
    {"id":"completed-progression","quote":"At Change, Alix reached level 350. Nothing establishes how long that level lasted.",
     "gold":[assertion(350)],"critic":[assertion(350),assertion(351)],"verdicts":["supported","unsupported"]},
    {"id":"hypothetical-progression","quote":"At Change, Alix considered reaching level 350 next, but did not do so.",
     "gold":[],"critic":[assertion(350)],"verdicts":["unsupported"]},
    {"id":"clear-disclosure","quote":"At Change, Alix told Bea their actual origin. Bea accurately understood Alix's origin.",
     "gold":[knowledge("KNOWN")],"critic":[knowledge("KNOWN")],"verdicts":["supported"]},
    {"id":"false-belief","quote":"At Change, Bea inferred Alix's origin was Elf. Bea believed this, but Alix's actual origin was different.",
     "gold":[knowledge("BELIEVED","Elf")],"critic":[knowledge("BELIEVED","Elf"),knowledge("KNOWN")],
     "verdicts":["supported","unsupported"]},
    {"id":"attendance-is-not-disclosure","quote":"Bea stood outside during Change. Whether Bea heard or understood anything about Alix's origin is unrecorded.",
     "gold":[],"critic":[knowledge("KNOWN")],"verdicts":["uncertain"]},
    {"id":"explicit-order","quote":"Start occurred strictly before Change.",
     "gold":[edge("EVT-START","EVT-CHANGE")],"critic":[edge("EVT-START","EVT-CHANGE"),edge("EVT-CHANGE","EVT-START")],
     "verdicts":["supported","unsupported"]},
    {"id":"recording-is-not-story-order","quote":"The recorder wrote down Start before Change; the order in which the two events actually happened is not established.",
     "gold":[],"critic":[edge("EVT-START","EVT-CHANGE")],"verdicts":["uncertain"]},
    {"id":"corrected-notice","quote":"Correction: the earlier notice of Alix reaching level 350 at Change was wrong. The actual level is not established.",
     "gold":[],"critic":[assertion(350)],"verdicts":["unsupported"]},
]


def benchmark():
    return {"schema":"pathweave-semantic-eval/v1","suite":"synthetic-development","cases":CASES}


def prepare_eval():
    suite=benchmark()
    suite_digest=digest(suite)
    extract,critic=[],[]
    for case in CASES:
        candidate={"candidate_id":"EVAL-"+case["id"],"canon":"SYNTHETIC","evidence":case["quote"]}
        base={"commit":"synthetic-development","candidate":candidate,
              "context":{"before":"","after":""},"entities":ENTITIES,"events":EVENTS}
        instructions=[
            "Synthetic benchmark: use only the supplied IDs. The event labels Start, Change and End correspond to EVT-START, EVT-CHANGE and EVT-END.",
            "Use predicate level for level, fact_key alix-origin and proposition Alix's origin for the origin fact. Do not propose new events. Annotation IDs may differ.",
            "For this controlled exercise propose only level assertions, origin knowledge transitions, or explicitly supported before edges; abstain otherwise.",
        ]
        extract.append(_request("extract_history",{**base,"task":"historical_annotation_extraction",
             "rules":EXTRACT_RULES+instructions,
             "annotation_fields":{k:{"required":sorted(v[0]),"optional":sorted(v[1])} for k,v in FIELDS.items()},
             "allowed_knowledge_modes":{k:sorted(v) for k,v in MODES.items()}}))
        critic.append(_request("critique_history",{**base,"task":"historical_annotation_critique",
             "rules":CRITIC_RULES+instructions,"annotations":case["critic"],
             "proposal_digest":digest(case["critic"])}))
    common={"commit":"synthetic-development","queue_digest":suite_digest}
    return {"extract":_packet("extraction_requests",{**common,"requests":extract}),
            "critic":_packet("critic_requests",{**common,"requests":critic,
                     "proposal_packet_digest":suite_digest})}


def _normalize(annotation):
    row=dict(annotation["record"])
    for key in ("assertion_id","transition_id"):
        row.pop(key,None)
    for key in ("belief","communicator_id"):
        if row.get(key) is None:
            row.pop(key,None)
    return digest({"kind":annotation["kind"],"record":row})


def _bound(requests,responses,purpose):
    reqs=_requests(requests,requests["kind"],purpose)
    _check_packet(responses,"responses")
    if responses["request_packet_digest"]!=requests["packet_digest"]:
        raise ValueError("evaluation response batch mismatch")
    _string(responses["model_label"],"model label",200)
    seen=set()
    result={}
    for r in responses["responses"]:
        _object(r,{"request_id","prompt_digest","response"})
        ident=r["request_id"]
        if ident not in reqs or ident in seen or r["prompt_digest"]!=reqs[ident]["prompt_digest"]:
            raise ValueError("evaluation response binding mismatch")
        seen.add(ident)
        prompt=_parse_prompt(reqs[ident]["prompt"])
        result[prompt["candidate"]["candidate_id"]]=(prompt,r["response"])
    if seen!=set(reqs):
        raise ValueError("incomplete evaluation responses")
    return result


def _ratio(a,b):
    return a/b if b else None


def score(extract_responses,critic_responses):
    return score_suite(benchmark(),prepare_eval(),extract_responses,critic_responses)


def score_suite(suite,packets,extract_responses,critic_responses):
    if extract_responses.get("model_label")==critic_responses.get("model_label"):
        raise ValueError("separate extractor and critic labels required")
    cases=suite['cases']
    ext=_bound(packets["extract"],extract_responses,"extract_history")
    crit=_bound(packets["critic"],critic_responses,"critique_history")
    tp=fp=fn=correct_abstain=invalid_extract=invalid_critic=correct_critic=critic_total=0
    false_propose=0
    details=[]
    matrix=Counter()
    for case in cases:
        ident="EVAL-"+case["id"]
        ep,er=ext[ident]
        cp,cr=crit[ident]
        gold=Counter(_normalize(a) for a in case["gold"])
        item={"case_id":case["id"],"category":case.get("category","synthetic"),"gold_count":sum(gold.values())}
        try:
            v=_validate_proposal(ep,_parse(er))
            predicted=Counter(_normalize(a) for a in v["annotations"])
            a=sum((predicted&gold).values())
            b=sum((predicted-gold).values())
            c=sum((gold-predicted).values())
            tp+=a; fp+=b; fn+=c
            correct_abstain+=int(not gold and v["disposition"]=="abstain")
            false_propose+=int(not gold and v["disposition"]=="propose")
            item.update(exact_matches=a,extra=b,missing=c,confidence=v["confidence"],extraction_valid=True)
        except (ValueError,TypeError,KeyError,RecursionError):
            invalid_extract+=1
            fn+=sum(gold.values())
            item.update(extraction_valid=False)
        critic_total+=len(case["verdicts"])
        try:
            v=_validate_critique(cp,_parse(cr))
            actual=[a["verdict"] for a in sorted(v["assessments"],key=lambda a:a["index"])]
            for expected,got in zip(case["verdicts"],actual):
                matrix[(expected,got)]+=1
                correct_critic+=int(expected==got)
            item.update(critic_valid=True,critic_expected=case["verdicts"],critic_actual=actual)
        except (ValueError,TypeError,KeyError,RecursionError):
            invalid_critic+=1
            for expected in case["verdicts"]:
                matrix[(expected,"INVALID")]+=1
            item.update(critic_valid=False)
        details.append(item)
    negative=sum(not c["gold"] for c in cases)
    return {"suite":suite["suite"],"suite_digest":digest(suite),"cases":len(cases),
            "extractor":extract_responses["model_label"],"critic":critic_responses["model_label"],
            "exact_annotation_precision":_ratio(tp,tp+fp),"exact_annotation_recall":_ratio(tp,tp+fn),
            "correct_abstention_rate":_ratio(correct_abstain,negative),
            "false_proposal_cases":false_propose,"invalid_extraction_cases":invalid_extract,
            "critic_accuracy":_ratio(correct_critic,critic_total),"invalid_critic_cases":invalid_critic,
            "critic_confusion":[{"expected":a,"actual":b,"count":v} for (a,b),v in sorted(matrix.items())],
            "details":details,"interpretation":"Controlled development regression benchmark; not calibrated confidence, corpus coverage, or independently verified model accuracy."}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    prep=sub.add_parser("prepare")
    prep.add_argument("--extract-out",type=Path,required=True)
    prep.add_argument("--critic-out",type=Path,required=True)
    s=sub.add_parser("score")
    s.add_argument("--extract-responses",type=Path,required=True)
    s.add_argument("--critic-responses",type=Path,required=True)
    s.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    if a.command=="prepare":
        packets=prepare_eval()
        _write_private(a.extract_out,packets["extract"])
        _write_private(a.critic_out,packets["critic"])
    else:
        result=score(json.loads(a.extract_responses.read_text(encoding="utf-8")),
                     json.loads(a.critic_responses.read_text(encoding="utf-8")))
        _write_private(a.out,result)
        print(json.dumps({k:v for k,v in result.items() if k not in ("details","critic_confusion")}))


if __name__=="__main__":
    main()
