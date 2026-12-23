// Exact reference model for a Lean certificate pilot. Run with Node.js.
const profiles = [
  ["R7", "11133", "12132", "1313 21312 311131213 312131113 3131 131212131 3121213", 4373476835167n],
  ["W13", "111321", "121331", "1313 21312 311131213 312131113 3131 131212131 2121311131212", 4373637185009n],
];

const alphabet = ["1", "2", "3"];
const radius = 20;
const scale = 10n ** 12n;
const reverse = (word) => [...word].reverse().join("");

function upper(prefix) {
  let [numerator, denominator] = prefix.length % 2 === 0 ? [4n, 5n] : [1n, 4n];
  for (const digit of reverse(prefix)) {
    [numerator, denominator] = [denominator, BigInt(digit) * denominator + numerator];
  }
  return [numerator, denominator];
}

for (const [name, leftRoot, rightRoot, banString, threshold] of profiles) {
  const bans = banString.split(" ");
  const hasBan = (word) => bans.some((ban) => word.includes(ban));
  const rootAt = (position) =>
    position === 0 ? "3" : position < 0 ? leftRoot[-position - 1] : rightRoot[position - 1];

  function impossible(left, right, center, incorrectlyBanAcrossMark = false) {
    const word = reverse(left) + "3" + right;
    if (center === null) return hasBan(word);
    const start = center - left.length;
    const mark = -start;
    for (let i = 0; i < word.length; i++) {
      const known = rootAt(start + i);
      if (known && known !== word[i]) return true;
    }
    if (incorrectlyBanAcrossMark || mark < 0 || mark >= word.length) return hasBan(word);
    return hasBan(word.slice(0, mark)) || hasBan(word.slice(mark + 1));
  }

  function capOK(left, right, cap = threshold) {
    const [a, b] = upper(left);
    const [c, d] = upper(right);
    return (3n * b * d + a * d + c * b) * scale <= cap * b * d;
  }

  function generate(left, right, center) {
    if (impossible(left, right, center) || capOK(left, right)) return ".";
    if (left.length === radius && right.length === radius) throw new Error("Open branch");
    const splitLeft = left.length <= right.length && left.length < radius;
    const children = alphabet.map((digit) =>
      splitLeft ? generate(left + digit, right, center) : generate(left, right + digit, center));
    return (splitLeft ? "L" : "R") + children.join("");
  }

  function verify(encoded, center) {
    let cursor = 0;
    function visit(left, right) {
      const tag = encoded[cursor++];
      if (tag === ".") return impossible(left, right, center) || capOK(left, right);
      if (tag === "L") return left.length < radius &&
        alphabet.every((digit) => visit(left + digit, right));
      if (tag === "R") return right.length < radius &&
        alphabet.every((digit) => visit(left, right + digit));
      return false;
    }
    return visit("", "") && cursor === encoded.length;
  }

  const positions = [null];
  for (let position = -radius; position <= radius; position++) {
    if (position !== 0) positions.push(position);
  }
  const trees = positions.map((position) => [position, generate("", "", position)]);
  if (!trees.every(([position, tree]) => verify(tree, position))) throw new Error("Replay failed");
  const bulk = trees[0][1];
  if (verify(bulk.slice(0, -1), null) || verify(bulk + ".", null)) {
    throw new Error("Malformed stream unexpectedly accepted");
  }
  if (name === "R7" && (
    impossible("", "11131213", -4) ||
    !impossible("", "11131213", -4, true) ||
    capOK("", "11131213", 3n * scale)
  )) throw new Error("Cross-mark control failed");

  const nearCount = trees.slice(1).reduce((total, [, tree]) => total + tree.length, 0);
  console.log(JSON.stringify({ name, trees: trees.length, bulk: bulk.length, near: nearCount }));
  if (process.argv.includes("--emit")) console.log(JSON.stringify({ name, trees }));
}