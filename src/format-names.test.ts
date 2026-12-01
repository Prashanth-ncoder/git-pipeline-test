import { test } from "node:test";
import assert from "node:assert/strict";
import { formatNames } from "./format-names.ts";

test("sorts names case-insensitively", () => {
	assert.equal(formatNames(["bob", "Ann", "Carl"]), "Ann, bob, Carl");
	assert.equal(formatNames(["apple", "Banana"]), "apple, Banana");
});

test("removes case-sensitive duplicates after trimming, keeping both case variants", () => {
	assert.equal(formatNames(["Ann", "ann ", "Ann"]), "Ann, ann");
});

test("drops empty and blank values", () => {
	assert.equal(formatNames(["bob", " Ann ", "", "Carl"]), "Ann, bob, Carl");
	assert.equal(formatNames(["  ", ""]), "");
});

test("returns an empty string for an empty list", () => {
	assert.equal(formatNames([]), "");
});

test("trims extra spaces around a single name", () => {
	assert.equal(formatNames([" Zoe "]), "Zoe");
});

test("handles 1,000 names with duplicates and blanks, sorted and unique", () => {
	const names = Array.from({ length: 1000 }, (_, i) =>
		i % 3 === 0 ? "  " : ` Name${(i * 7919) % 500} `,
	);
	const parts = formatNames(names).split(", ");
	const expectedDistinct = new Set(
		names.map((n) => n.trim()).filter((n) => n !== ""),
	);
	assert.equal(parts.length, expectedDistinct.size);
	assert.ok(parts.every((p) => p.length > 0));
	assert.equal(new Set(parts).size, parts.length);
	// Generated names contain no case-only ties, so a lowercase comparison is enough here.
	const sorted = [...parts].sort((a, b) => {
		const la = a.toLowerCase();
		const lb = b.toLowerCase();
		return la < lb ? -1 : la > lb ? 1 : 0;
	});
	assert.deepEqual(parts, sorted);
});

test("is a named export taking string[] and returning a string", () => {
	assert.equal(typeof formatNames, "function");
	assert.equal(typeof formatNames([]), "string");
});

test("keeps tabs and newlines as blank values", () => {
	assert.equal(formatNames(["\t", "\n ", "Zoe"]), "Zoe");
});

test("negative: a case-sensitive sort fails the mixed-case order check", () => {
	// A plain code-unit sort gives "Beta, Zeta, alpha"; the expected case-insensitive order is below.
	assert.equal(formatNames(["Zeta", "alpha", "Beta"]), "alpha, Beta, Zeta");
});

test("volume: 1,000 distinct names are all kept, sorted", () => {
	const names = Array.from({ length: 1000 }, (_, i) => `N${String(999 - i).padStart(4, "0")}`);
	const parts = formatNames(names).split(", ");
	assert.equal(parts.length, 1000);
	assert.equal(parts[0], "N0000");
	assert.equal(parts[999], "N0999");
});

test("volume: 1,000 blank values produce an empty string", () => {
	assert.equal(formatNames(Array.from({ length: 1000 }, () => "   ")), "");
});

test("does not mutate the input array", () => {
	const input = [" b", "a "];
	const copy = [...input];
	formatNames(input);
	assert.deepEqual(input, copy);
});
