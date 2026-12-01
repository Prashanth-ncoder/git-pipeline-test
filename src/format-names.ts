/**
 * Formats a list of names into one display string.
 *
 * - Trims each name and drops values that are empty after trimming.
 * - Removes duplicates (exact, case-sensitive, after trimming).
 * - Sorts case-insensitively; ties keep plain code-unit order (so "Ann" before "ann").
 * - Joins with ", ". Returns "" for an empty result.
 * - Never mutates the input array.
 */
export function formatNames(names: string[]): string {
	const seen = new Set<string>();
	const cleaned: string[] = [];

	for (const raw of names) {
		const name = raw.trim();
		if (name === "" || seen.has(name)) {
			continue;
		}
		seen.add(name);
		cleaned.push(name);
	}

	cleaned.sort((a, b) => {
		const lowerA = a.toLowerCase();
		const lowerB = b.toLowerCase();
		if (lowerA !== lowerB) {
			return lowerA < lowerB ? -1 : 1;
		}
		return a < b ? -1 : a > b ? 1 : 0;
	});

	return cleaned.join(", ");
}
