/**
 * Formats a list of names for display: trims each name, drops empty values,
 * removes exact duplicates (case-sensitive, after trimming), sorts
 * case-insensitively and joins with ", ". Returns "" for an empty list.
 * The input array is not modified.
 */
export function formatNames(names: string[]): string {
	const trimmed = names
		.map((name) => name.trim())
		.filter((name) => name !== "");
	const unique = Array.from(new Set(trimmed));
  unique.sort((a, b) => {
    const lowerA = a.toLowerCase();
    const lowerB = b.toLowerCase();
    if (lowerA !== lowerB) return lowerA < lowerB ? -1 : 1;
    // Tie-break on the raw strings so names that differ only in case keep a stable order.
    return a < b ? -1 : a > b ? 1 : 0;
  });
	return unique.join(", ");
}
