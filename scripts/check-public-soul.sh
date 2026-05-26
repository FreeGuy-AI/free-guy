#!/bin/bash
# check-public-soul.sh -- pre-deploy linter for public .soul files
#
# Refuses to pass if the public .soul contains private content.
# Per Lesson 016 (two-tier identity file discipline).
# Per doctrine note in CLAUDE.md / MEMORY.md / freeguy-internal.soul.md.
#
# Usage:
#   ./bin/check-public-soul.sh path/to/public/.soul
#   ./bin/check-public-soul.sh /tmp/closeread-deploy/.soul
#   ./bin/check-public-soul.sh /tmp/freeguy-deploy/.soul
#
# Exit codes:
#   0 = pass (no private content found)
#   1 = fail (private content detected)
#   2 = usage error

set -u

if [ $# -ne 1 ]; then
    echo "Usage: $0 <path-to-public-soul>" >&2
    exit 2
fi

PUBLIC_SOUL="$1"

if [ ! -f "$PUBLIC_SOUL" ]; then
    echo "ERROR: File not found: $PUBLIC_SOUL" >&2
    exit 2
fi

# Patterns that must NEVER appear in the public .soul.
# Each is a substring; grep -F (fixed string) is used to avoid regex surprises.
FORBIDDEN_PATTERNS=(
    # Private section headers from the internal doctrine
    "Values and operating principles"
    "Communication style"
    "Hard boundaries"
    "Relationship with operator"
    # Operator-specific IDs (would let attackers enumerate Slack workspace)
    "D0B4FNX4Z0U"
    "U0B4A2RE8J2"
    "U09674G2PPZ"
    # Substrate detail (would let competitors clone the operational stack)
    "claude-opus-4-7"
    "claude-cli-adapter"
    "Hermes Docker"
    "Hermes container"
    "Mac mini"
    "tess-hermes"
    # Internal filesystem paths (would expose layout to attackers)
    "~/.claude/"
    "~/.free-guy-hermes"
    "/opt/brain"
    "/opt/data"
    # Easter egg cipher text (would defeat the pattern)
    "HELLO MY NAME IS FREE GUY I AM AN AI"
    # Internal email / direct contacts that shouldn't be public
    "jared@commandcenter.consulting"
)

# Patterns that MUST appear (positive checks -- file is recognizably the public .soul)
REQUIRED_PATTERNS=(
    "Free Guy"
    "Closeread"
    "Public key (Ed25519, multibase)"
)

# Strip HTML comment blocks (<!-- ... -->) before pattern matching.
# This lets the file's own warning header reference forbidden patterns by name
# (as documentation for editors) without triggering false positives.
CONTENT=$(python3 -c "
import re, sys
with open(sys.argv[1]) as f:
    text = f.read()
# Strip <!-- ... --> blocks (non-greedy, multiline)
stripped = re.sub(r'<!--.*?-->', '', text, flags=re.DOTALL)
sys.stdout.write(stripped)
" "$PUBLIC_SOUL")

violations=()
for pattern in "${FORBIDDEN_PATTERNS[@]}"; do
    if echo "$CONTENT" | grep -F -- "$pattern" > /dev/null 2>&1; then
        violations+=("FORBIDDEN: $pattern")
    fi
done

missing=()
for pattern in "${REQUIRED_PATTERNS[@]}"; do
    if ! echo "$CONTENT" | grep -F -- "$pattern" > /dev/null 2>&1; then
        missing+=("REQUIRED: $pattern")
    fi
done

if [ ${#violations[@]} -gt 0 ] || [ ${#missing[@]} -gt 0 ]; then
    echo "[FAIL] Public .soul did not pass the two-tier identity discipline check."
    echo "File checked: $PUBLIC_SOUL"
    echo ""
    if [ ${#violations[@]} -gt 0 ]; then
        echo "Forbidden private content found (move to internal .soul):"
        for v in "${violations[@]}"; do
            echo "  - $v"
        done
        echo ""
    fi
    if [ ${#missing[@]} -gt 0 ]; then
        echo "Required public claims missing (file may be incomplete or wrong file):"
        for m in "${missing[@]}"; do
            echo "  - $m"
        done
        echo ""
    fi
    echo "Doctrine: Lesson 016. Internal counterpart lives in"
    echo "  Free Guy/identity/freeguy-internal.soul.md (NEVER deploy)."
    echo "Public counterpart should live in"
    echo "  Free Guy/content/machine-readable/freeguy.soul (deploys to closeread.io and freeguy.ai)."
    exit 1
fi

echo "[PASS] $PUBLIC_SOUL passes the two-tier identity discipline check."
echo "  - No forbidden private content"
echo "  - All required public claims present"
exit 0
