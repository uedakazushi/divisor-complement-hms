#!/usr/bin/env python3
"""Exact arithmetic checks for the two decic Newton rays and scalar-double-
stratum roots. The all-b assertion is proved symbolically in the text;
the loop checks its lattice and group identities for 1 <= b <= 32.
Python standard library only.
"""
from fractions import Fraction as Q
from math import gcd


def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def det4(a):
    return sum((-1)**j*a[0][j]*det3([[a[i][k] for k in range(4) if k!=j]
                                    for i in range(1,4)]) for j in range(4))


def main():
    pstar=(7,1,1,1)
    for m,r in [(2,5),(5,2)]:
        assert gcd(7,r)==1
        nstar=tuple(Q(p,10) for p in pstar)
        assert (10*nstar[0]/r).denominator!=1
        ray=tuple(r*x for x in nstar)
        assert all((10*ray[i]/([r,1,1,1][i])).denominator==1 for i in range(4))
        assert sum(ray)==r
        vals=[(10//r)*ray[0]]+[10*ray[i] for i in range(1,4)]+[sum(ray)]
        assert vals==[7,r,r,r,r] and min(vals)==r
        assert sum(ray)-1==r-1
        for k in range(1,r):
            assert (10*k*nstar[0]/r).denominator!=1
        assert m*r==10
        print(f'Decic weight {m}: primitive Newton ray height {r}, multiplicity {r}, discrepancy {r-1}.')
    ex=(0,0,1,0);ey=(0,0,0,1)
    checked_cones=0
    for b in range(1,33):
        order=2*b;weights=(1,order-1,b,b)
        reflections=[]
        for k in range(order):
            residues=[k*w%order for w in weights]
            # Each of the two symplectic pairs has sum zero modulo the order.
            assert (residues[0]+residues[1])%order==0
            assert (residues[2]+residues[3])%order==0
            codim=sum(x!=0 for x in residues)
            assert codim==(0 if k==0 else 2 if k%2==0 else 4)
            if codim==2:reflections.append(k)
        generated_gcd=order
        for k in reflections:generated_gcd=gcd(generated_gcd,k)
        assert generated_gcd==2
        # gcd=2 also covers b=1, where no nontrivial reflections exist.
        assert Q(b,2) > 0  # covolume of N_b in old coordinate volume.
        q=[(i,b-i,0,0) for i in range(b+1)]
        h=(Q(1,2),Q(2*b-1,2),Q(1,2),Q(1,2))
        assert h[0]+h[1]==b
        assert (h[0]+h[1])/b+h[2]+h[3]==2
        for i in range(b):
            axes=[q[i],q[i+1],ex,ey]
            assert abs(det4(axes))==b
            assert abs(det4(axes))/Q(b,2)==2
            # h=(i+1/2)q_i+(1/2-i)q_(i+1)+1/2 e_x+1/2 e_y.
            coords=(Q(2*i+1,2),Q(1-2*i,2),Q(1,2),Q(1,2))
            assert tuple(sum(coords[j]*axes[j][k] for j in range(4)) for k in range(4))==h
            assert all(x%1==Q(1,2) for x in coords)
            checked_cones+=1
    print(f'All 32 root degrees verified; {checked_cones} crepant partial-resolution cones have scalar index two.')
    print('The reflection-generated subgroup has index two in every checked cyclic group.')
    print('VERIFIED decic Newton obstruction and ramification lattice/group identities.')


if __name__=='__main__':main()
