#ifndef MEMORY_H
#define MEMORY_H

void swap(int* a, int* b) {
    if (a == nullptr || b == nullptr) {
        return;
    }
    int tmp = *a;
    *a = *b;
    *b = tmp;
}

unsigned char get_byte(unsigned int n, int byte_index) {
    return (unsigned char)((n >> (byte_index * 8)) & 0xFFu);
}

char* address_plus(char* base, int offset) {
    return base + offset;
}

int array_as_int(const char* arr) {
    unsigned int result = 0;
    for (int i = 0; i < 4; i++) {
        result |= ((unsigned int)(unsigned char)arr[i]) << (i * 8);
    }
    return (int)result;
}

#endif
