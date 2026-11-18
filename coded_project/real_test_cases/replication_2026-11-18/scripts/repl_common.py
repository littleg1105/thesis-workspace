"""Shared constants of the replication of 18 November 2026.

The replication changes no file of the lab. It imports the frozen lab code (coded_project/secreqgen at commit
6742916: scripts/tuning_lib, scripts/xproject_*.py, the prompt versions v0_old and s1_word_3000) and gives it
other inputs: the new stories, the documentation folder and the source tree of each of the ten products, and
its own output folders below this experiment folder. Importing this module reads no file and loads no model.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path

EXP: Path = Path(__file__).resolve().parents[1]          # .../real_test_cases/replication_2026-11-18
RTC: Path = EXP.parent                                   # .../real_test_cases
SECREQGEN: Path = RTC.parent / "secreqgen"
for _p in (SECREQGEN / "src", SECREQGEN / "scripts"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from tuning_lib import paths as P  # noqa: E402
from tuning_lib import search as S  # noqa: E402
from tuning_lib import xproject as X  # noqa: E402
from tuning_lib.final_test import FinalTestBuilder  # noqa: E402
from tuning_lib.guard import WriteGuard  # noqa: E402
from tuning_lib.prompts import Story  # noqa: E402

if P.RTC.resolve() != RTC.resolve():
    raise RuntimeError("the lab code and the experiment folder are not in the same workspace")

INPUTS: Path = EXP / "inputs"            # <product>/user_stories.json and system_context.yaml (both methods read these)
OLD_SEARCH: Path = EXP / "old_search"    # passages of the method OLD (search by meaning + code search)
WORD_SEARCH: Path = EXP / "word_search"  # passages of the method NEW (word search, whole pages)
RUNS: Path = EXP / "runs"                # generations: prompts, answers, attempts, cost
JUDGING: Path = EXP / "judging"
PROTOCOL: Path = EXP / "PROTOCOL.md"

VERSIONS: tuple[str, ...] = ("v0_old", "s1_word_3000")
METHOD: dict[str, str] = {"v0_old": "OLD", "s1_word_3000": "NEW"}
MODELS: tuple[str, ...] = P.MODELS       # ("qwen3.8:27b", "gemma4:26b")
REPEATS = 3
SEARCH_OPTION = "word_3000"


@dataclass(frozen=True)
class Product:
    name: str
    prefix: str        # story ids are <prefix>-RP-00N
    docs_dir: Path     # the documentation snapshot
    repo_folder: str   # folder below real_test_cases/repos
    group: str         # "original" (final test), "search_only" (search comparison of 16 November), "new"
    phase: int         # 1 = documentation is on the disk; 2 = documentation snapshot needs the author's decision


def _p(name: str, prefix: str, docs: Path, repo: str, group: str, phase: int = 1) -> Product:
    return Product(name, prefix, docs, repo, group, phase)


SNAPSHOTS: Path = EXP / "docs_snapshots"
PRODUCTS: dict[str, Product] = {p.name: p for p in (
    _p("mastodon", "MT", RTC / "mastodon" / "docs", "mastodon", "original"),
    _p("keycloak", "KC", RTC / "extracted_docs_md" / "keycloak", "keycloak", "original"),
    _p("bitwarden", "BW", RTC / "bitwarden-test-data", "bitwarden-server", "original"),
    _p("gitlab", "GL", RTC / "gitlab" / "docs", "gitlab", "search_only"),
    _p("mattermost", "MM", RTC / "mattermost" / "docs", "mattermost", "search_only"),
    _p("grafana", "GR", P.REPOS_ROOT / "grafana" / "docs" / "sources", "grafana", "new"),
    _p("discourse", "DC", SNAPSHOTS / "discourse", "discourse", "new", 2),
    _p("joomla", "JM", SNAPSHOTS / "joomla", "joomla", "new", 2),
    _p("nextcloud", "NC", SNAPSHOTS / "nextcloud", "nextcloud", "new", 2),
    _p("strapi", "ST", SNAPSHOTS / "strapi", "strapi", "new", 2),
)}

# Writes go only below this experiment folder. Each folder of an earlier experiment is forbidden.
GUARD: WriteGuard = WriteGuard(
    allowed_roots=(EXP,),
    forbidden_roots=(P.STUDY2, P.STUDY2B, P.DATA, P.REPOS_ROOT, P.TUNING_ROOT, P.FINAL_TEST_ROOT),
    forbidden_names=("study2", "study2b"),
)


def apply_patches() -> None:
    """Point the lab code to the inputs and the output folders of the replication. No logic changes.

    1. Each of the ten products goes into the allow-list of tuning_lib.xproject (documentation folder, source tree).
    2. The stored passages of the word search are read from this experiment folder, one file for each product.
       (The lab keeps one shared file for its three products; here each product has its own file, so PROJECTS
       of tuning_lib.search is empty for the file name only.)
    """
    for product in PRODUCTS.values():
        X.ALLOWED_PRODUCTS[product.name] = X.XProduct(
            name=product.name, docs_dir=product.docs_dir, repo_dir=P.REPOS_ROOT / product.repo_folder)
    S.SEARCH_ROOT = WORD_SEARCH
    S.PROJECTS = ()


def load_stories(product: str) -> dict[str, Story]:
    """The new stories of one product (inputs/<product>/user_stories.json)."""
    return X.load_xstories(product, rtc_root=INPUTS)


class ReplBuilder(FinalTestBuilder):
    """The prompt builder of the final test with the stories and the passages of the replication.

    v0_old shows the block of the old search. s1_word_3000 puts the passages of the word search in the place of
    its documentation passages and applies its other passage changes, as in the final test. A story for which
    the old search found no documentation keeps the fixed line of the final test and stays in the run.
    """

    def __init__(self, products: tuple[str, ...]) -> None:
        super().__init__(products, arm="main", retrieval_root=OLD_SEARCH)
        self.rtc_root = INPUTS  # the system description: inputs/<product>/system_context.yaml

    def stories(self) -> dict[str, Story]:
        if self._stories is None:
            loaded: dict[str, Story] = {}
            for product in self.projects:
                loaded.update(load_stories(product))
            self._stories = loaded
        return self._stories


def phase_products(phase: int | None = None) -> list[str]:
    return [p.name for p in PRODUCTS.values() if phase is None or p.phase == phase]
