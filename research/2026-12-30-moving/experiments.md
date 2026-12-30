# Proof and source checks, 30 December 2026 UTC

Local analytical work based on `3ef5164734b67a055364158f544887b1540ae5b3`
on `codex/berstein-20261228`. The pinned `upstream` is unchanged at
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. No numerical evidence
enters the dimension or infimum arguments. The two endpoints move
by one common unimodular pair throughout.

* Read [Lindenstrauss, Mohammadi and Wang, Theorem 1.1](https://arxiv.org/pdf/2211.11099v2#page=3)
  for the diagonal group, expanding segment of parameter length
  one, Sobolev error and periodic alternative. The arithmetic
  lattice here is a product. The volume comparison, integer
  matrices, derivative after rescaling and exceptional covers
  are in [orbit.md](orbit.md). Uniformity only concerns the
  exponents, with constants permitted on each compact chart.
* Used the [earlier renewal estimate and its norm check](../2026-12-28-slices/renewal.md)
  based on [Algom, Rodriguez Hertz and Wang](https://arxiv.org/pdf/2306.01275v2#page=33).
  Rechecked the changes for two distinct systems, a smooth
  function with nonzero partials, and passive parameters
  in [slices.md](slices.md). Uniform rejection of a fraction of
  bad cubes is measured in powers of their side lengths.
* Used the [Besicovitch projection theorem](https://arxiv.org/pdf/0706.2646#page=2)
  on compact unrectifiable products of finite length. Checked
  the dense subgroup argument at the fixed terminal vertices
  and the normalized subrectangle selection separately
  in [critical.md](critical.md).
* Used [Moreira, Theorem 1](https://arxiv.org/pdf/1612.05782#page=3)
  for continuity, the equality of the strict and weak sublevel
  dimensions, and the passage to the two spectra. The proof
  in [heights.md](heights.md) only needs a finite-type outer
  approximation below a strictly larger cap and does not
  assume that a half-dimension plateau is impossible.

For the local review read `research/2026-12-30-two-lattices/orbits.md`,
`research/2026-12-28-slices/{compact,renewal}.md`,
`research/2026-12-28-components/support.md` and the files here.
Reference and display delimiters were checked with a local
`python3 -BS` Markdown scan. No executable theorem checker was run.
The next question is to replace the power cover for failures by
a uniform open set of simultaneous contacts in the transfer problem.
