a=[2 3 1
    1 -2 4
    3 8 -2
    4 -1 9];
b=[4
    -5
    13
    -6];
ab=[a b];
if rank(a)==rank(ab)
    rref(ab)
end
