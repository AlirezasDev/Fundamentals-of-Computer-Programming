#ifndef BITS_H
#define BITS_H

int count_on_bits(int n) {
    unsigned int val = (unsigned int)n;
    int count = 0;
    while (val > 0) {
        count += (int)(val & 1u);
        val >>= 1;
    }
    return count;
}

int make_bits(int n, int m) {
    if (n <= 0) {
        return 0;
    }
    int result = 0;
    for (int i = 0; i < n; i++) {
        if (i > 0) {
            result <<= (m + 1);
        }
        result |= 1;
    }
    return result;
}

#endif
