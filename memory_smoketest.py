# memory_smoketest.py

import uuid
from mem0 import Memory
from mem0_config import get_mem0_config
from mem0_safe import safe_add, safe_search, safe_init_memory


def banner(title: str):
    print("\n" + "=" * 80)
    print(title)
    print("=" * 80)


def show_results(label: str, results: dict, max_items: int = 5):
    print(f"\n{label}")
    items = (results or {}).get("results", [])
    if not items:
        print("  (no results)")
        return
    for i, r in enumerate(items[:max_items], start=1):
        mem = r.get("memory", "")
        score = r.get("score")
        print(f"  {i}. {mem}" + (f" (score: {score:.4f})" if isinstance(score, (int, float)) else ""))


def main():
    m = safe_init_memory(get_mem0_config())
    if m is None:
        print("Memory init failed due to vector dimension mismatch.")
        return
    user_id = f"tester_{uuid.uuid4().hex[:8]}"

    # --------------------------
    # SECTION 1: ADD DATA
    # --------------------------
    banner("SECTION 1: ADD DATA")
    for text in [
        "I enjoy mountain biking and hiking.",
        "I like to drink smoothies every day.",
        "My favorite food is pizza.",
        "I ran a half marathon last year and want to improve my time.",
    ]:
        print(f"Adding: {text}")
        safe_add(m, text, user_id=user_id)

    print(f"\nDone adding memories for user_id = {user_id}")

    # --------------------------
    # SECTION 2: TEST DATA
    # --------------------------
    banner("SECTION 2: TEST DATA")

    res_food = safe_search(m, "food", user_id=user_id, limit=5)
    show_results("Search: 'food'", res_food)

    res_hiking = safe_search(m, "hiking", user_id=user_id, limit=5)
    show_results("Search: 'hiking'", res_hiking)

    other_user = f"{user_id}_other"
    res_other = safe_search(m, "pizza", user_id=other_user, limit=5)
    show_results(f"Search: 'pizza' (other user_id: {other_user})", res_other)

    banner("DONE")


if __name__ == "__main__":
    main()