# Hammered silver wrap ring

![Three-quarter view of the silver wrap ring with a recessed cross and engraved initials](HammerAngle.png)

**Blender 5.3 · Python · Sterling silver · 21 mm inner diameter**

I adapted a photographed wrap ring by LjBijewelry into a digital model for lost-wax casting. The challenge was to make a continuous mesh look like two ends of a forged silver band folded over each other. I flattened the upper end, narrowed the seam and softened the sides while keeping the hammer marks visible across the shoulders.

![Top view showing the transition from the recessed cross to the flattened overlap](Hammer21.png)

The cross sits below the surface beside the overlap. The initials А. А. Г. Г. follow the inside of the band. Both details are cut into the mesh. The top is left plain for a possible future gold accent.

## Explore the model

| Version | Blender scene | STL in mm | Volume | Estimated mass |
| --- | --- | --- | ---: | ---: |
| Ring alone | [Open scene](Silver_21_Hammer_10g.blend) | [View mesh](Silver_21_Hammer_10g.stl) | 966.18 mm³ | 10.01 g |
| With casting sprue | [Open scene](Ag925_21_CAST.blend) | [View mesh](Ag925_21_CAST.stl) | 998.66 mm³ | 10.35 g |

<img src="Ag925_21_CAST.png" alt="Upright ring with a tapered sprue marked 21 at the bottom of the band" width="360">

## From the band to the casting pattern

I used AI-assisted Python scripting in Blender to orient the ring upright, build a tapered sprue from a series of cross-sections and join it to the underside of the band. The raised size mark travels with the sprue and comes off when the jeweler removes it.

To rebuild the casting version, run the following in a **working copy** of this folder. The script replaces the casting scene, STL and render. It uses Arial Bold from the Windows Fonts folder for the size mark.

~~~sh
blender -b Silver_21_Hammer_10g.blend --python cast.py
~~~

## Check the meshes

Run **python audit.py** from the project directory with Python 3.11. The script checks that each directed edge has one opposite edge, sums signed tetrahedral volumes and estimates mass using 10.36 g/cm³. Both meshes passed the edge check. This check alone cannot detect self-intersections or assess casting quality.

These images are Blender renders. The model has no shrinkage compensation. Confirm scale, sprue placement and finishing allowances with the casting workshop before printing. Final weight and surface relief will depend on the alloy and finishing process.
