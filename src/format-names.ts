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

	const keyed = cleaned.map((name) => ({ name, lower: name.toLowerCase() }));
	keyed.sort((a, b) => {
		if (a.lower !== b.lower) {
			return a.lower < b.lower ? -1 : 1;
		}
		if (a.name === b.name) {
			return 0;
		}
		return a.name < b.name ? -1 : 1;
	});

	return keyed.map((item) => item.name).join(", ");
}
