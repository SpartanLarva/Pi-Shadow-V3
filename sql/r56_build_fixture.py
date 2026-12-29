#!/usr/bin/env python3
"""R56 TEST-ONLY fixture generator. Extracts the executable DDL fences of the pinned R50-C1 F4 specification
(git blob 1f02e3888dd561fd379340296e2847f59d50dd1d) into one SQL file, verbatim. Nothing is invented or edited.
Included fences (1-based line numbers of the opening and closing fence lines in that blob):
  387-427 roles, schema, domains, result type   433-1080 tables, indexes, ALTERs   1163-1305 guard and check functions
  1324-1377 trigger attachments
Excluded: 1088-1134 views (no F4 dependency), 1409-1412 and later prose/grants (handled in the R56 grants file).
The single textual change is the removal of the DL-053 parameter GRANT line, which the run applies separately, as the
bootstrap superuser, in its own session (DL-053 installation sequence).
Usage: python3 -I sql/r56_build_fixture.py <spec path> <output path>
"""
import hashlib
import sys

# Fence 642-698 (research_outcome, outcome_evidence, outcome_review) is emitted AFTER fence 819-862: outcome_evidence has FOREIGN KEYs to
# rss.artifact_publication_slot and rss.artifact_generation, which the pinned blob defines in later fences (forward references; the first
# execution attempt failed with: relation "rss.artifact_generation" does not exist). Reordering moves whole fences; no text is edited.
FENCES = [(387, 427), (433, 451), (461, 510), (516, 547), (555, 633), (710, 749), (759, 806), (819, 862), (642, 698),
          (872, 907), (915, 959), (965, 998), (1008, 1080), (1163, 1305), (1324, 1377)]
# Declared substitution 2 (found on second execution): in rss.check_slot_state the spec writes
#   IF v_proj IS DISTINCT FROM CASE WHEN ... THEN 'CONFLICT_HOLD' ELSE 'OPEN' END THEN
# PL/pgSQL ends the IF condition at the first THEN, so this is a syntax error. The only change is parentheses around the CASE expression.
CASE_OLD = "IF v_proj IS DISTINCT FROM CASE WHEN v_kind = 'CONFLICT_HOLD_ENTERED' THEN 'CONFLICT_HOLD' ELSE 'OPEN' END THEN"
CASE_NEW = "IF v_proj IS DISTINCT FROM (CASE WHEN v_kind = 'CONFLICT_HOLD_ENTERED' THEN 'CONFLICT_HOLD' ELSE 'OPEN' END) THEN"
GRANT = 'GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;'


def main(spec, out):
    data = open(spec, 'rb').read()
    lines = data.decode('utf-8').split('\n')
    parts = ['-- R56 TEST-ONLY FIXTURE, generated verbatim from the pinned R50-C1 specification fences. NOT a rollout or migration.',
             '-- Run only against a disposable cluster, as its bootstrap superuser, in its own session. Synthetic data only.',
             '\\set ON_ERROR_STOP on']
    for a, b in FENCES:
        assert lines[a - 1].startswith('```sql') and lines[b - 1].strip() == '```', (a, b)
        body = '\n'.join(lines[a:b - 1])
        if (a, b) == (387, 427):
            assert body.count(GRANT) == 1
            body = body.replace(GRANT, '-- (DL-053 GRANT omitted from this file; applied separately by the bootstrap superuser)')
        if (a, b) == (1163, 1305):
            assert body.count(CASE_OLD) == 1
            body = body.replace(CASE_OLD, CASE_NEW + '   -- R56 declared substitution (parentheses added)')
        parts.append('-- ---- spec fence lines %d-%d ----' % (a, b))
        parts.append(body)
    open(out, 'w').write('\n'.join(parts) + '\n')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
