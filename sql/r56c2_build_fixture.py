#!/usr/bin/env python3
"""R56-C2 TEST-ONLY builder. Derives the corrected F4 DDL fixture from the pinned R50-C1 specification (git blob
1f02e3888dd561fd379340296e2847f59d50dd1d) with ONLY the two DL-061 errata (R56-C1 proposal, blob 7c601dc4570cbf35a7ed01d72b0acbc0cbee8d70):
  F01  the unit made of the outcome_evidence comment line, table and index (spec lines 669-687) is moved, byte for byte, to immediately
       after the last index of the artifact_generation block (spec line 861); research_outcome and outcome_review are not moved.
  F02  in rss.check_slot_state the CASE expression of the IF condition is parenthesized.
Installation steps that are not edits of the DDL: the DL-053 GRANT line is removed from the roles fence (it is run separately by the
bootstrap superuser), and the output is split in two parts so that the GRANT can run between role creation and the schema load.
Part A = spec fence lines 388-426 (roles, schema, domains, result type). Part B = fences 433-1080 (with F01) and 1163-1377 (with F02).
Views (1088-1134) and prose are not included. Usage: python3 -I sql/r56c2_build_fixture.py <spec> <part A out> <part B out> <comparison out>
"""
import difflib
import sys

GRANT = 'GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;'
FENCES_B = [(433, 451), (461, 510), (516, 547), (555, 633), (642, 698), (710, 749), (759, 806), (819, 862), (872, 907),
            (915, 959), (965, 998), (1008, 1080), (1163, 1305), (1324, 1377)]
OLD_IF = "  IF v_proj IS DISTINCT FROM CASE WHEN v_kind = 'CONFLICT_HOLD_ENTERED' THEN 'CONFLICT_HOLD' ELSE 'OPEN' END THEN"
NEW_IF = "  IF v_proj IS DISTINCT FROM (CASE WHEN v_kind = 'CONFLICT_HOLD_ENTERED' THEN 'CONFLICT_HOLD' ELSE 'OPEN' END) THEN"


def body(L, a, b):
    assert L[a - 1].startswith('```sql') and L[b - 1].strip() == '```', (a, b)
    return L[a:b - 1]          # lines a+1 .. b-1 (1-based)


def main(spec, outa, outb, outcmp):
    L = open(spec, encoding='utf-8').read().split('\n')
    # ---- original (uncorrected) text of the same fences, for the comparison
    orig_a = body(L, 387, 427)
    assert orig_a.count(GRANT) == 1
    part_a = [x for x in orig_a if x != GRANT]          # only the GRANT line itself is removed
    orig_b, part_b = [], []
    for a, b in FENCES_B:
        seg = body(L, a, b)
        orig_b += ['-- ---- spec fence lines %d-%d ----' % (a, b)] + seg
        if (a, b) == (642, 698):
            # F01 step 1: remove the unit (spec lines 669-687) and the single blank line before it (spec line 668)
            first = 669 - (a + 1)                           # index of line 669 inside seg
            last = 687 - (a + 1)
            unit = seg[first:last + 1]
            assert unit[0].startswith('-- Evidence rows are written ONLY') and unit[-1].startswith('CREATE INDEX outcome_evidence_generation_ix')
            assert seg[first - 1] == ''
            moved_unit = unit
            seg = seg[:first - 1] + seg[last + 1:]
        if (a, b) == (819, 862):
            # F01 step 2: the 6.3 fence is built after the 5.4 fence in this loop, so the unit is known here
            assert seg[-1].startswith('CREATE INDEX artifact_generation_recovers_ix')
            seg = seg + [''] + moved_unit
        if (a, b) == (1163, 1305):
            assert seg.count(OLD_IF) == 1
            seg = [NEW_IF if x == OLD_IF else x for x in seg]
        part_b += ['-- ---- spec fence lines %d-%d ----' % (a, b)] + seg
    open(outa, 'w').write('\n'.join(part_a) + '\n')
    open(outb, 'w').write('\n'.join(part_b) + '\n')
    # ---- deterministic comparison
    o_all = orig_a + orig_b
    n_all = part_a + part_b
    out = ['R56-C2 deterministic comparison: pinned baseline fences (A+B, original order) versus the generated fixture (A+B)',
           'Unified diff, zero context lines (lines starting "-" exist only in the baseline, "+" only in the fixture):']
    out += [x for x in difflib.unified_diff(o_all, n_all, 'baseline', 'fixture', lineterm='', n=0)]
    removed = [x for x in o_all if x not in set(n_all)]
    out.append('')
    out.append('Expected changes: (1) removed line: the DL-053 GRANT; (2) F01 unit of %d lines moved; (3) one blank line moved with it; '
               '(4) F02: one IF line replaced.' % len(moved_unit))
    # multiset check: baseline lines minus GRANT minus old IF == fixture lines minus new IF
    a = sorted(x for x in o_all if x != GRANT and x != OLD_IF)
    b = sorted(x for x in n_all if x != NEW_IF)
    out.append('Multiset of lines equal after excluding the GRANT line and the one IF line: %s' % (a == b))
    # moved unit position
    ia = n_all.index(moved_unit[0]); ib = n_all.index('CREATE INDEX artifact_generation_recovers_ix  ON rss.artifact_generation (recovers_generation_id)            WHERE recovers_generation_id IS NOT NULL;')
    out.append('Unit follows the last artifact_generation index immediately (blank line between): %s' % (ia == ib + 2 and n_all[ib + 1] == ''))
    out.append('research_outcome and outcome_review remain in their fence, order unchanged: %s' % (
        n_all.index('CREATE TABLE rss.research_outcome (') < n_all.index('CREATE TABLE rss.outcome_review (') < n_all.index('CREATE TABLE rss.artifact_publication_slot (')))
    assert a == b
    open(outcmp, 'w').write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main(*sys.argv[1:5])
