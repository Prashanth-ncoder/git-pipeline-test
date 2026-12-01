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
