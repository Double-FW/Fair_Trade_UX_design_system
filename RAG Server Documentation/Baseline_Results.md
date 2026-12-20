# Retrieval baseline — Fair_Trade_UX_design_system

Source pin: `c5812fd27f42eec4da240de77e84af3d37b5d1f6`. 45 selected sources, 1212 chunks in 4 compressed JSONL shards; 3 soft target oversize chunks retained intact, 45 sources lack YAML frontmatter. See manifest for source-by-source metadata gaps. All remain review-only.

V1 development measured top-five hit floor: 20/28. V2 uses separate mandatory evidence groups. V1 and v2 use the same questions, not independently sampled evaluations.

## Development

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 71.4% | 71.4% | 71.4% | 0.422 | 50.0% |
| fielded_lexical | 75.0% | 71.4% | 67.9% | 0.488 | 57.1% |
| lexical_fusion | 75.0% | 73.2% | 71.4% | 0.497 | 57.1% |

28 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

## Challenge

| Engine | Any hit@5 | Recall@5 | Complete@5 | MRR@10 | Paired complete@5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bm25 | 87.5% | 56.2% | 25.0% | 0.604 | 25.0% |
| fielded_lexical | 75.0% | 50.0% | 25.0% | 0.525 | 25.0% |
| lexical_fusion | 87.5% | 56.2% | 25.0% | 0.562 | 25.0% |

8 evidence-bearing and two unavailable cases; explicit answer decisions: zero.

These observed floors are regression diagnostics, not targets or release criteria. The published challenge set is small and public. Complete evidence scores reflect initial, incomplete judgements; unjudged passages may be relevant. No model inference, answer generation, abstention, runtime permissions, conformance or participant outcomes evaluated. Run python eval_v2.py --json /tmp/rag-eval.json for full per-case rankings and slices.
