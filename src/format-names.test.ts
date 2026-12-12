import { test } from "node:test";
import assert from "node:assert/strict";
import { formatNames } from "./format-names.ts";

test("sorts names case-insensitively", () => {
	assert.equal(formatNames(["bob", "Alice", "carol"]), "Alice, bob, carol");
});

test("removes duplicate names", () => {
	assert.equal(formatNames(["Alice", "Bob", "Alice"]), "Alice, Bob");
});

test("keeps names that differ only in case as separate entries", () => {
  assert.equal(formatNames(["alice", "Alice"]), "Alice, alice");
});

test("collapses duplicates that differ only by surrounding spaces", () => {
  assert.equal(formatNames(["Alice", " Alice "]), "Alice");
});

test("returns an empty string for an empty list", () => {
	assert.equal(formatNames([]), "");
});

test("trims extra spaces and drops empty names", () => {
	assert.equal(formatNames(["  Alice  ", "", "   ", "Bob"]), "Alice, Bob");
});

test("does not modify the input array", () => {
	const input = ["bob", "Alice"];
	formatNames(input);
	assert.deepEqual(input, ["bob", "Alice"]);
});

test("returns an empty string when every name is blank", () => {
	assert.equal(formatNames(["", " ", "\t", "\n"]), "");
});

test("returns a single name without separators", () => {
	assert.equal(formatNames(["  Zoe  "]), "Zoe");
});

test("keeps spaces inside a name", () => {
	assert.equal(formatNames(["Mary  Ann", "Bob"]), "Bob, Mary  Ann");
});

test("handles a single entry repeated many times", () => {
	const input = Array.from({ length: 1000 }, () => "Alice");
	assert.equal(formatNames(input), "Alice");
});

test("handles a large list with duplicates, blanks and mixed case", () => {
	const input: string[] = [];
	for (let i = 0; i < 5000; i++) {
		input.push(`name${String(i % 500).padStart(3, "0")}`);
		input.push("   ");
		input.push(` NAME${String(i % 500).padStart(3, "0")} `);
	}
	const result = formatNames(input);
	const parts = result.split(", ");
	// 500 distinct lowercase names plus 500 distinct uppercase names.
	assert.equal(parts.length, 1000);
	// Case-only variants keep a stable order: raw code-point tie-break puts "NAME000" before "name000".
	assert.equal(parts[0], "NAME000");
	assert.equal(parts[1], "name000");
	assert.equal(new Set(parts).size, parts.length);
});

test("sorts a large list in case-insensitive order", () => {
	const input = Array.from({ length: 2000 }, (_, i) => `N${(2000 - i).toString().padStart(4, "0")}`);
	const parts = formatNames(input).split(", ");
	assert.equal(parts.length, 2000);
	const lowered = parts.map((p) => p.toLowerCase());
	const sorted = [...lowered].sort();
	assert.deepEqual(lowered, sorted);
});
