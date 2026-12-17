#!/usr/bin/env python3
"""Unit tests for shared/editorial/tetralogy_lint.py (formal-wild allowlist, metaphors, chronology, audio hygiene)."""

import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tetralogy_lint as tl


class TetralogyLintTests(unittest.TestCase):
    def test_formal_wild_predicates_exempted(self):
        formal_cases = [
            "Tame and wild ramification behave differently in characteristic p.",
            "A wildly ramified local extension has nontrivial wild inertia.",
            "Alexander's horned sphere yields a wild embedding, a wild sphere, wild arcs, and wild knots.",
            "Drozd's tame/wild and tame-wild dichotomy separates tame algebras from wild representation type.",
            "Wild representations of wild quivers and wild type categories resist parametrization.",
            "Shestakov and Umirbaev resolved Nagata's conjecture on wild automorphisms of polynomial rings.",
            "Mazur's swindle concentrates knots at a wild point or wild infinite points.",
        ]
        for text in formal_cases:
            with self.subTest(text=text):
                errs = [f for f in tl.check_lexical("formal.md", text, False) if f.severity == "ERROR"]
                self.assertEqual(errs, [], f"Unexpected false positive on: {text}")

    def test_colloquial_wild_flagged(self):
        colloquial_cases = [
            "Conjecturing that wildly different worlds on opposite sides of mathematics match.",
            "The quotient field can be any wild, enormous field extension imaginable.",
            "### 3. Reverse-Engineering Conjectural Shells Around Wild Problems",
            "Historically, when faced with a wild iterative puzzle like Collatz.",
        ]
        for text in colloquial_cases:
            with self.subTest(text=text):
                errs = [f for f in tl.check_lexical("colloq.md", text, False) if f.rule == "banned_hyperbole:wild"]
                self.assertEqual(len(errs), 1, f"Expected colloquial wild to be flagged in: {text}")

    def test_literal_neurobiology_and_physics_exemptions(self):
        ok_text = (
            "Penrose conjectured quantum-gravitational wavefunction collapses in microtubules. "
            "Cortical recycling is not an innate organ evolved for abstract algebra."
        )
        errs = [f for f in tl.check_lexical("literal.md", ok_text, False) if f.severity == "ERROR"]
        self.assertEqual(errs, [])

    def test_figurative_metaphors_still_flagged(self):
        bad_text = "The journal acted as an organ of mathematical gravity and unstoppable momentum."
        rules = sorted(f.rule for f in tl.check_lexical("bad.md", bad_text, False) if f.severity == "ERROR")
        self.assertEqual(rules, ["banned_metaphor:gravity", "banned_metaphor:momentum", "banned_metaphor:organ (figurative)"])

    def test_chronology_and_audio_hygiene(self):
        good = "In 1829–1830 (197 BM) and c. 300 BCE (c. 2325 BM), up to 0 AM (2026 CE), proofs are sorry-free."
        self.assertEqual(tl.check_chronology("ok.md", good, False), [])
        self.assertEqual(tl.check_audio_hygiene("ok.md", good, False), [])

        bad = "In 1964 (63 BM), at 0 AM, we ran zero-sorry checks."
        self.assertEqual(len(tl.check_chronology("bad.md", bad, False)), 1)
        self.assertEqual(len(tl.check_audio_hygiene("bad.md", bad, False)), 2)


if __name__ == "__main__":
    unittest.main()
