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
		return lowerA < lowerB ? -1 : lowerA > lowerB ? 1 : 0;
	});
	return unique.join(", ");
}
