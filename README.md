# Hammered silver wrap ring

![Three-quarter view of the silver wrap ring with a recessed cross and engraved initials](HammerAngle.png)

**Blender 5.3 · Python · Sterling silver · 21 mm inner diameter**

I adapted a photographed wrap ring by LjBijewelry into a digital model for lost-wax casting. The challenge was to make a continuous mesh look like two ends of a forged silver band folded over each other. I flattened the upper end, narrowed the seam and softened the sides while keeping the hammer marks visible across the shoulders.

![Top view of the recessed cross and flattened overlap](Hammer21.png)

The cross sits below the surface beside the overlap. The initials А. А. Г. Г. follow the inside of the band. Both details are cut into the mesh. The two views above show the design before sprue attachment.

## Final casting pattern

[Blender scene](Ag925_21_CAST.blend) · [STL mesh in millimeters](Ag925_21_CAST.stl)

<img src="Ag925_21_CAST.png" alt="Final ring with a tapered sprue marked 21" width="360">

A Python script in Blender oriented the ring upright, built a tapered sprue from a series of cross-sections, and joined it to the underside of the band. The raised size mark comes off with the sprue.

| Measurement | Final model with sprue |
| --- | ---: |
| Inner diameter | 21 mm |
| Triangles | 366,234 |
| Volume | 998.66 mm³ |
| Estimated mass | 10.35 g |

## Mesh verification

Run **python audit.py Ag925_21_CAST.stl** with Python 3.11. The script checks that each directed edge has one opposite edge, sums signed tetrahedral volumes and estimates mass using 10.36 g/cm³. The mesh passed the edge check. This check alone cannot detect self-intersections or assess casting quality.

These images are Blender renders. The model has no shrinkage compensation. Confirm scale, sprue placement and finishing allowances with the casting workshop before printing. Final weight and surface relief will depend on the alloy and finishing process.

---

**Grigor Apinyan** · Available for remote work and freelance projects  
[apinyangrigor@gmail.com](mailto:apinyangrigor@gmail.com) · [LinkedIn](https://www.linkedin.com/in/grigor-apinyan-967949444/)
