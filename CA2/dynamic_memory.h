#ifndef DYNAMIC_MEMORY_H
#define DYNAMIC_MEMORY_H

#include <stdlib.h>

int* repeat_value(int value, int count) {
    if (count <= 0) {
        return nullptr;
    }
    int* arr = (int*)malloc((size_t)count * sizeof(int));
    if (arr == nullptr) {
        return nullptr;
    }
    for (int i = 0; i < count; i++) {
        arr[i] = value;
    }
    return arr;
}

int* range(int from, int to) {
    if (to < from) {
        return nullptr;
    }
    int count = to - from + 1;
    int* arr = (int*)malloc((size_t)count * sizeof(int));
    if (arr == nullptr) {
        return nullptr;
    }
    for (int i = 0; i < count; i++) {
        arr[i] = from + i;
    }
    return arr;
}

#endif
