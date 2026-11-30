"""
Small SiV-in-diamond cluster for figures.

Cuts a cube of diamond centred on the SiV (Si at the bond centre between
two removed neighbouring C atoms) and marks the two empty sites as vacancy
dummy atoms. The cluster is placed in a P1 cell just slightly larger than the cluster, so VESTA draws
it exactly once (no periodic copies).

  HALF = 0.5   ->  6 C  (only the six nearest neighbours of the Si)
  HALF = 0.75  -> 24 C  (about 3 atoms along each row/axis)   <- default
  HALF = 0.875 -> 62 C  (about 4 atoms along each row/axis)

Vacancies: label V1/V2, type symbol He (stand-in; "V" would mean vanadium).
"""
import numpy as np

A = 3.567          # diamond lattice constant (Angstrom)
HALF = 0.75        # half-width of the cube around the Si, in units of A
PAD = 0.001        # gap between outermost atom centres and the cell edge (Angstrom);
                   # tiny but > 0, so atoms sit just inside the cell and VESTA adds no copies
VAC_SYMBOL = "He"

# --- generate diamond positions (in units of A) around the origin -----------
fcc = np.array([[0, 0, 0], [0, .5, .5], [.5, 0, .5], [.5, .5, 0]])
basis = np.vstack([fcc, fcc + 0.25])
r = range(-3, 3)
pos = np.array([b + [i, j, k] for i in r for j in r for k in r for b in basis])

# --- SiV: remove the bonded pair (0,0,0)-(1/4,1/4,1/4), Si at the midpoint ---
vac1 = np.array([0.0, 0.0, 0.0])
vac2 = np.array([0.25, 0.25, 0.25])
si = 0.5 * (vac1 + vac2)

pos = pos - si                                   # centre everything on the Si
vac1, vac2, si = vac1 - si, vac2 - si, np.zeros(3)

keep = np.all(np.abs(pos) <= HALF + 1e-6, axis=1)
is_vac = (np.linalg.norm(pos - vac1, axis=1) < 1e-6) | \
         (np.linalg.norm(pos - vac2, axis=1) < 1e-6)
carbon = pos[keep & ~is_vac]

# --- cell just big enough for the cluster, cluster centred at 0.5 ------------
extent = 2 * np.abs(carbon).max() * A            # cluster width in Angstrom
BOX = round(extent + 2 * PAD, 3)

def to_frac(p):
    return p * A / BOX + 0.5

rows = [(f"C{k+1}", "C", to_frac(p)) for k, p in enumerate(carbon)]
rows += [("Si1", "Si", to_frac(si)),
         ("V1", VAC_SYMBOL, to_frac(vac1)), ("V2", VAC_SYMBOL, to_frac(vac2))]

with open("SiV.cif", "w") as f:
    f.write("data_SiV_cluster\n")
    f.write(f"_cell_length_a {BOX}\n_cell_length_b {BOX}\n_cell_length_c {BOX}\n")
    f.write("_cell_angle_alpha 90\n_cell_angle_beta 90\n_cell_angle_gamma 90\n")
    f.write("_symmetry_space_group_name_H-M 'P 1'\n_symmetry_Int_Tables_number 1\n")
    f.write("loop_\n_symmetry_equiv_pos_as_xyz\n'x, y, z'\n")
    f.write("loop_\n_atom_site_label\n_atom_site_type_symbol\n"
            "_atom_site_fract_x\n_atom_site_fract_y\n_atom_site_fract_z\n"
            "_atom_site_occupancy\n")
    for lab, sym, p in rows:
        f.write(f"{lab:6s} {sym:3s} {p[0]:.6f} {p[1]:.6f} {p[2]:.6f} 1.0\n")

d_si = np.linalg.norm(carbon * A, axis=1)
print(f"{len(carbon)} C + 1 Si + 2 V written to SiV.cif, cell {BOX} A")
print(f"C neighbours of Si within 2.0 A: {np.sum(d_si < 2.0)} "
      f"(at {np.round(np.sort(d_si)[:6], 3)} A)")