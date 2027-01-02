# Geometry, Mensuration, Trigonometry and Coordinate Geometry

These are the shape-and-measure patterns that appear in bank and government written math. Each pattern gives:
- the idea,
- the formula,
- a worked example with full steps,
- and a **Trap** line.

All answers were checked by script. Use π = 22/7 when the numbers are multiples of 7; otherwise use 3.1416, or leave the answer in terms of π.

---

## 1. Triangles ★★★

### 1.1 Basic facts

- The angles add up to **180°**.
- An exterior angle equals the sum of the two opposite interior angles.
- Any two sides together are longer than the third side.
- Equal sides face equal angles.

### 1.2 Pythagoras and common triples

In a right triangle, hypotenuse² = base² + height².

Learn these triples (and their multiples): **3-4-5, 5-12-13, 8-15-17, 7-24-25, 20-21-29**.

**Example.** A 13 m ladder leans on a wall with its foot 5 m from the wall. How high does it reach?
- h = √(13² − 5²) = √(169 − 25) = √144 = **12 m**.

### 1.3 Similar triangles

If two triangles are similar, their matching sides are in the same ratio. The ratio of their areas is the **square** of the side ratio.

**Example.** A 6 m pole casts a 4 m shadow. At the same time, a tree casts a 10 m shadow. How tall is the tree?
- The triangles are similar, so h/10 = 6/4, giving h = **15 m**.

**Trap:** if the sides are in the ratio 1 : 2, the areas are in the ratio 1 : 4, not 1 : 2.

### 1.4 Area formulas

| Case | Area |
|---|---|
| Base and height | ½ × base × height |
| Two sides and the angle between them | ½ ab sin C |
| Three sides (Heron) | √(s(s − a)(s − b)(s − c)), where s = (a + b + c)/2 |
| Equilateral, side a | (√3/4) a² |
| Right triangle | ½ × (the two legs) |

**Example (Heron).** Sides 13, 14, 15.
- s = 21.
- Area = √(21 × 8 × 7 × 6) = √7056 = **84**.

**Example (equilateral).** Side 6 cm. Area = (√3/4) × 36 = 9√3 ≈ **15.59 cm²**.

---

## 2. Circles ★★

**Facts**

| Fact | Statement |
|---|---|
| Angle at the centre | Twice the angle at the circumference on the same arc |
| Angle in a semicircle | 90° |
| Same segment | Angles on the same arc are equal |
| Cyclic quadrilateral | Opposite angles add to 180° |
| Tangent | Perpendicular to the radius at the point of contact |
| Two tangents from a point | Equal in length |
| Perpendicular from the centre to a chord | Bisects the chord |

**Formulas (θ in degrees):**
- circumference = 2πr
- area = πr²
- arc length = (θ/360) × 2πr
- sector area = (θ/360) × πr²

**Example 1.** Arc length for r = 14 cm, θ = 90°:
(90/360) × 2 × (22/7) × 14 = **22 cm**.

**Example 2.** Sector area for r = 7 cm, θ = 60°:
(60/360) × (22/7) × 49 = **77/3 ≈ 25.67 cm²**.

**Example 3.** A chord of length 16 cm in a circle of radius 10 cm. How far is it from the centre?
- The perpendicular from the centre halves the chord: 8 cm.
- d = √(10² − 8²) = **6 cm**.

---

## 3. Polygons ★★

For a polygon with n sides:
- sum of interior angles = (n − 2) × 180°;
- each interior angle (regular polygon) = (n − 2) × 180°/n;
- each exterior angle (regular) = 360°/n, and interior + exterior = 180°;
- number of diagonals = n(n − 3)/2.

**Example 1.** Each interior angle of a regular octagon = 6 × 180/8 = **135°**.

**Example 2.** A regular polygon has interior angles of 140°. How many sides?
- Exterior = 180 − 140 = 40°, so n = 360/40 = **9**.

**Example 3.** Diagonals of a decagon = 10 × 7/2 = **35**.

**Trap:** work backwards through the **exterior** angle. It is the fastest way to find n.

---

## 4. Mensuration in 2D ★★★

| Shape | Area | Perimeter |
|---|---|---|
| Rectangle l × b | lb | 2(l + b) |
| Square, side a | a² (or diagonal²/2) | 4a |
| Parallelogram | base × height | 2(a + b) |
| Trapezium | ½ (sum of the parallel sides) × height | sum of the sides |
| Rhombus, diagonals d₁, d₂ | ½ d₁d₂ | 4a, where a = √((d₁/2)² + (d₂/2)²) |
| Circle | πr² | 2πr |
| Ring (radii R, r) | π(R² − r²) | — |

**Example 1 (path around a field).** A field is 40 m × 30 m, with a 2.5 m wide path around the **outside**. Find the area of the path.
- The outer rectangle is (40 + 5) × (30 + 5) = 45 × 35 = 1575 m².
- Path area = 1575 − 1200 = **375 m²**.

**Trap:** the width is added on **both sides**, so add 2 × 2.5 = 5, not 2.5.

**Example 2 (ring).** Outer radius 14 cm, inner radius 7 cm.
- Area = (22/7)(196 − 49) = (22/7)(147) = **462 cm²**.

**Example 3.** A trapezium with parallel sides 10 and 16 and height 6: area = ½ × 26 × 6 = **78**.

**Example 4.** A rhombus with diagonals 12 and 16: area = 96, and side = √(36 + 64) = **10**.

---

## 5. Mensuration in 3D ★★★

| Solid | Volume | Curved / lateral surface | Total surface |
|---|---|---|---|
| Cube, side a | a³ | 4a² | 6a² |
| Cuboid l × b × h | lbh | 2h(l + b) (the four walls) | 2(lb + bh + hl) |
| Cylinder | πr²h | 2πrh | 2πr(r + h) |
| Cone (slant l = √(r² + h²)) | ⅓πr²h | πrl | πr(r + l) |
| Sphere | (4/3)πr³ | — | 4πr² |
| Hemisphere (solid) | (2/3)πr³ | 2πr² | 3πr² |

**Example 1 (cylinder).** r = 7 cm, h = 10 cm.
- V = (22/7)(49)(10) = **1540 cm³**.
- Curved surface = 2(22/7)(7)(10) = **440 cm²**.
- Total = 440 + 2 × 154 = **748 cm²**.

**Example 2 (cone).** r = 3 and h = 4, so l = 5.
- V = ⅓π(9)(4) = **12π** ≈ 37.70.
- Curved surface = π(3)(5) = **15π**.

**Example 3 (melting and recasting).** A metal sphere of radius 6 cm is melted into small spheres of radius 2 cm. How many?
- The volume stays the same: number = (4/3)π6³ ÷ (4/3)π2³ = (6/2)³ = **27**.

**Example 4 (water tank).** A tank measures 2 m × 1.5 m × 1 m. A pipe fills it at 25 litres per minute. How long does it take?
- V = 3 m³ = 3000 L (1 m³ = 1000 L).
- Time = 3000/25 = **120 min** = 2 hours.


**Trap:** the four walls of a room = 2h(l + b); the floor and ceiling are extra. Also, 1 m³ = 1000 litres, and 1 litre = 1000 cm³.

---

## 6. Trigonometry ★★★

### 6.1 Ratios and the standard angles

For an angle θ in a right triangle:
- sin = opposite/hypotenuse
- cos = adjacent/hypotenuse
- tan = opposite/adjacent

| θ | 0° | 30° | 45° | 60° | 90° |
|---|---|---|---|---|---|
| sin | 0 | 1/2 | 1/√2 | √3/2 | 1 |
| cos | 1 | √3/2 | 1/√2 | 1/2 | 0 |
| tan | 0 | 1/√3 | 1 | √3 | undefined |

Memory trick: sin of 0, 30, 45, 60, 90 is √0/2, √1/2, √2/2, √3/2, √4/2. cos is the same list in reverse.

### 6.2 Identities

- sin²θ + cos²θ = 1
- 1 + tan²θ = sec²θ
- 1 + cot²θ = cosec²θ
- sin(90° − θ) = cos θ

**Example.** If sin θ = 3/5 (θ acute), find cos θ and tan θ.
- cos θ = √(1 − 9/25) = **4/5**.
- tan θ = (3/5)/(4/5) = **3/4**.

**Example (prove).** (1 − cos²θ)(1 + cot²θ) = 1.
- LHS = sin²θ × cosec²θ = sin²θ × 1/sin²θ = **1** = RHS.

### 6.3 Heights and distances

- The **angle of elevation** is measured looking **up** from the horizontal.
- The **angle of depression** is measured looking **down** from the horizontal.
- The angle of depression from A to B equals the angle of elevation from B to A.

**Example 1.** From a point 30 m from the foot of a tower, the angle of elevation of the top is 60°. Find the height.
- tan 60° = h/30, so h = 30√3 ≈ **51.96 m**.

**Example 2 (two observers).** From two points on the same side of a tower, 40 m apart in a straight line, the angles of elevation are 60° (nearer point) and 30° (farther point). Find the height.
- Let the nearer point be x m from the tower.
  - At the nearer point: h = x tan 60° = x√3.
  - At the farther point: h = (x + 40) tan 30° = (x + 40)/√3.
- So x√3 = (x + 40)/√3, which gives 3x = x + 40 and x = 20.
- h = 20√3 ≈ **34.64 m**.

**Example 3.** From the top of a 50 m building, the angle of depression of a car is 30°. How far is the car from the building?
- tan 30° = 50/d, so d = 50√3 ≈ **86.60 m**.

**Trap:** draw the figure first and mark the right angle at the foot of the tower. Most errors come from putting the angle at the wrong corner.

---

## 7. Coordinate geometry ★★

| Item | Formula |
|---|---|
| Distance between (x₁, y₁) and (x₂, y₂) | √((x₂ − x₁)² + (y₂ − y₁)²) |
| Midpoint | ((x₁ + x₂)/2, (y₁ + y₂)/2) |
| Section formula, ratio m : n (internal) | ((mx₂ + nx₁)/(m + n), (my₂ + ny₁)/(m + n)) |
| Slope | m = (y₂ − y₁)/(x₂ − x₁) |
| Line through a point with slope m | y − y₁ = m(x − x₁) |
| Slope-intercept form | y = mx + c |
| Parallel / perpendicular lines | m₁ = m₂ / m₁m₂ = −1 |
| Area of a triangle | ½ \|x₁(y₂ − y₃) + x₂(y₃ − y₁) + x₃(y₁ − y₂)\| |
| Circle, centre (h, k), radius r | (x − h)² + (y − k)² = r² |

**Example, with A(2, 3) and B(8, 11):**
- AB = √(36 + 64) = **10**.
- Midpoint = **(5, 7)**.
- Slope = 8/6 = **4/3**.
- Line: y − 3 = (4/3)(x − 2), so 3y − 9 = 4x − 8, giving **4x − 3y + 1 = 0**. Check with B: 32 − 33 + 1 = 0 ✓.
- The point dividing AB in the ratio 1 : 3 = ((1 × 8 + 3 × 2)/4, (1 × 11 + 3 × 3)/4) = **(3.5, 5)**.

**Example (area).** A(1, 2), B(4, 6), C(7, 2).
- Area = ½ |1(6 − 2) + 4(2 − 2) + 7(2 − 6)| = ½ |4 + 0 − 28| = **12**.
- If the area comes out 0, the three points lie on one line.

**Example (circle).** Centre (2, −3), radius 5:
- (x − 2)² + (y + 3)² = 25, which expands to **x² + y² − 4x + 6y − 12 = 0**.

---

## 8. Practice ★★★

1. A right triangle has legs 7 and 24. Find the hypotenuse and the area.
2. Find the area of a triangle with sides 9, 10 and 17.
3. Each exterior angle of a regular polygon is 24°. Find the number of sides and each interior angle.
4. A circle's circumference is 88 cm. Find its area.
5. A room is 8 m × 6 m × 4 m. Find the cost of painting the four walls and the ceiling at Tk 50 per m².
6. A cylindrical tank has radius 0.7 m and height 2 m. How many litres does it hold?
7. A solid cube of side 12 cm is melted into cubes of side 3 cm. How many small cubes are made?
8. A 100 m kite string makes an angle of 30° with the ground. How high is the kite?
9. Walking 20 m towards a tower, the angle of elevation of its top changes from 30° to 45°. Find the height.
10. For (−1, 2) and (3, −2), find the distance and the equation of the line.

<details><summary>Answers</summary>

1. 7-24-25 triple: hypotenuse **25**, area ½ × 7 × 24 = **84**.
2. s = 18. Area = √(18 × 9 × 8 × 1) = √1296 = **36**.
3. n = 360/24 = **15**; interior angle = 180 − 24 = **156°**.
4. 2πr = 88, so r = 14 and area = (22/7)(196) = **616 cm²**.
5. Walls = 2 × 4 × (8 + 6) = 112 m²; ceiling = 48 m²; total 160 m². Cost = **Tk 8,000**.
6. V = (22/7)(0.49)(2) = 3.08 m³ = **3,080 litres**.
7. (12/3)³ = **64**.
8. h = 100 sin 30° = **50 m**.
9. At 45°, h = x. At 30°, h = (x + 20)/√3. So x√3 = x + 20, giving x = 20/(√3 − 1) ≈ 27.32. h ≈ **27.32 m** (= 10(√3 + 1)).
10. Distance = √(16 + 16) = **4√2 ≈ 5.66**. Slope = −4/4 = −1, so y − 2 = −(x + 1), giving **x + y − 1 = 0**.

</details>

---

## Formula sheet

| Topic | Formula |
|---|---|
| Heron | √(s(s − a)(s − b)(s − c)) |
| Equilateral triangle | (√3/4) a² |
| Arc / sector | (θ/360) 2πr / (θ/360) πr² |
| Polygon | interior sum (n − 2)180; exterior 360/n; diagonals n(n − 3)/2 |
| Trapezium / rhombus | ½(a + b)h / ½ d₁d₂ |
| Cylinder | V = πr²h; CSA = 2πrh; TSA = 2πr(r + h) |
| Cone | V = ⅓πr²h; CSA = πrl; l = √(r² + h²) |
| Sphere / hemisphere | V = (4/3)πr³, SA = 4πr² / V = (2/3)πr³, TSA = 3πr² |
| Four walls | 2h(l + b) |
| Units | 1 m³ = 1000 L; 1 L = 1000 cm³ |
| Trig identities | sin² + cos² = 1; 1 + tan² = sec²; 1 + cot² = cosec² |
| Heights | tan θ = height / horizontal distance |
| Coordinates | distance, midpoint, section ((mx₂ + nx₁)/(m + n), …), slope, y − y₁ = m(x − x₁) |
| Triangle area (coordinates) | ½ \|x₁(y₂ − y₃) + x₂(y₃ − y₁) + x₃(y₁ − y₂)\| |
