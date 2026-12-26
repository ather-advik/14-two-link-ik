# two-link-ik

A planar inverse-kinematics calculation for a two-link arm, returning one of the two geometric elbow branches.

## How it works

The solver uses the cosine rule for the relative joint angle and trigonometry for the shoulder angle. It selects θ₂ = −acos(c₂), so the returned branch is the negative-angle branch in this coordinate convention.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m two_link_ik "{"x_m":1,"y_m":1,"l1_m":1,"l2_m":1}"
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

Link lengths and target coordinates are in metres; returned angles are radians. Targets outside the reachable annulus raise ValueError. Joint limits, obstacles, dynamics, and alternate branch selection are not modeled.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
