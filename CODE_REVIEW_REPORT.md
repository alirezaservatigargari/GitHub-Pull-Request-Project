# Code Review Report

## Pull request
- PR: [#2 — Add report script for code review practice](https://github.com/alirezaservatigargari/GitHub-Pull-Request-Project/pull/2)
- Branch: `code-review-demo` → `main`
- Final status: **Merged**
- Merge method: Squash
- Merge commit: `a38b02d8824a56adb4c17af3251f800bd586af6b`

## Review process
1. The reviewer left two inline comments:
   - Replace the unclear function name `do_it` with a descriptive name.
   - Replace the unexplained numeric literal `100` with a named constant.
2. The reviewer submitted **Request changes**, asking for both items to be addressed.
3. The author updated `src/report.py`:
   - Added `THRESHOLD = 100`.
   - Renamed the function to `filter_values_above_threshold`.
   - Updated the call in `main()`.
4. The reviewer submitted **Approve** after checking the corrections.
5. The pull request was squash-merged into `main`.

## Final implementation
```python
THRESHOLD = 100


def filter_values_above_threshold(values):
    result = []
    for value in values:
        if value > THRESHOLD:
            result.append(value)
    return result


def main():
    data = [45, 120, 80, 150]
    print(filter_values_above_threshold(data))


if __name__ == "__main__":
    main()
```

## Evidence links
- [Pull request and conversation](https://github.com/alirezaservatigargari/GitHub-Pull-Request-Project/pull/2)
- [Final merged source file](https://github.com/alirezaservatigargari/GitHub-Pull-Request-Project/blob/main/src/report.py)
- [Merge commit](https://github.com/alirezaservatigargari/GitHub-Pull-Request-Project/commit/a38b02d8824a56adb4c17af3251f800bd586af6b)

## Screenshot evidence
For a complete visual submission, save genuine GitHub screenshots in the `scr/` directory:
- `01_pr_overview.png` — PR title, branches, and changed file.
- `02_inline_review_comments.png` — the two inline comments in Files changed.
- `03_request_changes.png` — the Request changes review.
- `04_corrected_code.png` — corrected `src/report.py`.
- `05_approval.png` — the final Approved review.
- `06_merged_pr.png` — the merged PR status and merge commit.

Screenshots are intentionally not fabricated; capture them from the actual GitHub pages.
