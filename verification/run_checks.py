#!/usr/bin/env python3
"""Run exact checks in an isolated build directory; source certificates stay unchanged."""
from pathlib import Path
import argparse, json, os, shutil, subprocess, sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
PROGRAMS=['verify_quintic_triangulation.py', 'verify_double_octic_triangulation.py', 'verify_numerics.py', 'verify_sextic_stack_triangulation.py', 'verify_half_lattice_obstruction.py', 'verify_sextic_quadratic_base_change.py', 'verify_sextic_base_change_lattices.py', 'verify_doran_morgan.py', 'verify_decic_partial_fan.py', 'verify_decic_quadratic_local.py', 'verify_orbifold_torus_indices.py', 'verify_sextic_kummer_groups.py', 'verify_sextic_double_polarization_hh.py', 'verify_sextic_weight2_fan.py', 'verify_terminal_smooth_crepant_comparison.py', 'verify_coordinate_kummer.py', 'verify_coordinate_boundary_hh.py', 'verify_octic_weight4_fan.py', 'verify_decic_newton_ramification.py', 'verify_sextic_all_degree_hh.py', 'verify_cup_algebra.py', 'verify_free_diagonal_and_smoothing.py', 'verify_octic_integral_comparison.py', 'verify_integral_cup_and_bv_lattice.py', 'verify_boundary_bv_lattice.py', 'verify_filtered_bv_classification.py', 'verify_quintic_symmetry.py', 'verify_connes_reconstruction.py', 'verify_real_hilbert_reconstruction.py', 'verify_cyclic_higher_operations.py', 'verify_ktop_numerics.py', 'verify_integral_borel_gerbe.py', 'verify_one_winding_module_reconstruction.py', 'verify_bockstein_profile.py', 'verify_finite_borel.py', 'verify_integral_koszul.py', 'verify_generation.py', 'verify_ramified_lifts.py', 'verify_compact_five.py', 'verify_uncurved_image.py', 'verify_integral_mixed.py', 'verify_ramified_cohomology.py', 'verify_integral_obstructions.py', 'verify_period.py', 'verify_thom_minimal.py', 'mixed_extension_verify.py', 'verify_arithmetic.py', 'integral_hh_verify.py', 'verify_character_action.py', 'verify_connes_lattice.py', 'thom_verify.py', 'character_verify.py', 'verify_residual_connes.py', 'identity_higher_verify.py', 'verify_identity_cyclic_model.py', 'mixed_classification_verify.py', 'verify_normalization.py', 'verify_prime_power_detection.py', 'verify_window_projection.py', 'verify_finite_bar.py', 'verify_away_five_axis.py', 'verify_e4_groups.py', 'verify_determinant_frontier.py', 'verify_arithmetic_sharpness.py', 'verify_character_coherence.py', 'verify_norm_intersection_audit.py', 'verify_cyclic_extension.py']
NEW_MATH=['verify_cy4_collision.py', 'verify_cy4_general_polarization.py', 'verify_cy4_finite_characteristic.py']
PROGRAMS.extend(NEW_MATH)
RELATIVE_MODEL=['verify_relative_threefold_model.py', 'verify_relative_orlov_generators.py', 'verify_relative_section_deformations.py', 'verify_relative_floer_comparison.py', 'verify_relative_symmetry.py']
PROGRAMS.extend(RELATIVE_MODEL)
SUITES={'new_math':NEW_MATH, 'all':PROGRAMS, 'geometry':['verify_quintic_triangulation.py', 'verify_double_octic_triangulation.py', 'verify_numerics.py', 'verify_sextic_stack_triangulation.py', 'verify_half_lattice_obstruction.py', 'verify_sextic_quadratic_base_change.py', 'verify_sextic_base_change_lattices.py', 'verify_doran_morgan.py', 'verify_decic_partial_fan.py', 'verify_decic_quadratic_local.py', 'verify_orbifold_torus_indices.py', 'verify_sextic_kummer_groups.py', 'verify_sextic_double_polarization_hh.py', 'verify_sextic_weight2_fan.py', 'verify_terminal_smooth_crepant_comparison.py', 'verify_coordinate_kummer.py', 'verify_coordinate_boundary_hh.py', 'verify_octic_weight4_fan.py', 'verify_decic_newton_ramification.py', 'verify_sextic_all_degree_hh.py', 'verify_octic_integral_comparison.py', 'verify_free_diagonal_and_smoothing.py'], 'restart':['verify_character_coherence.py', 'verify_cyclic_extension.py', 'verify_norm_intersection_audit.py', 'verify_away_five_axis.py', 'verify_e4_groups.py', 'verify_determinant_frontier.py', 'verify_arithmetic_sharpness.py', 'verify_finite_bar.py']}
SUITES['relative_model']=RELATIVE_MODEL
SUITES['smoothing']=['verify_fermat_smoothing.py', 'verify_generation_projector.py', 'verify_coordinate_word.py', 'verify_diagonal_generation.py', 'verify_absolute_ordered.py', 'verify_period_subdivision.py', 'verify_chain_formality.py', 'verify_endpoint_obstruction.py', 'verify_root_windows.py', 'verify_root_defect.py', 'verify_proper_cover.py', 'verify_character_euler.py', 'verify_tube_orthogonal.py', 'verify_meridian_lifts.py', 'verify_root_grothendieck.py', 'verify_point_component.py', 'verify_point_reflections.py', 'verify_star_windows.py', 'verify_outer_complex.py', 'verify_deck_height.py', 'verify_shear_height.py', 'verify_chow_triples.py']
PROGRAMS.extend(SUITES['smoothing'])
CERTIFICATES=['global_triangulation_exact.json', 'double_octic_global_triangulation_exact.json', 'sextic_stack_triangulation_exact.json', 'sextic_weight2_fan_exact.json', 'octic_weight4_fan_exact.json', 'decic_partial_fan_exact.json']

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--suite',choices=tuple(SUITES),default='restart')
    args=parser.parse_args()
    if not __debug__: raise RuntimeError('Run without -O; the checks use assertions.')
    if sys.version_info<(3,10): raise RuntimeError('Python 3.10 or later is required.')
    dest=ROOT/'build'/'verification'/args.suite
    dest.mkdir(parents=True,exist_ok=True)
    for p in HERE.glob('*.py'):
        if p.name!='run_checks.py': shutil.copyfile(p,dest/p.name)
    for name in CERTIFICATES: shutil.copyfile(HERE/name,dest/name)
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONUNBUFFERED='1',PYTHONUTF8='1',PYTHONIOENCODING='utf-8')
    env.pop('PYTHONOPTIMIZE',None)
    records=[]
    for name in SUITES[args.suite]:
        run=subprocess.run([sys.executable,str(dest/name)],cwd=dest,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (dest/(name+'.log')).write_text(run.stdout)
        records.append({'script':name,'returncode':run.returncode})
        (dest/'summary.json').write_text(json.dumps({'suite':args.suite,'checks':records},indent=2))
        print(name, 'PASS' if run.returncode==0 else 'FAIL',flush=True)
        if run.returncode: raise SystemExit(run.returncode)
    print(f'{len(records)} checks passed; reports: {dest}')

if __name__=='__main__': main()
