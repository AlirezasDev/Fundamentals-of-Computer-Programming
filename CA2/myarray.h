#ifndef MYARRAY_H
#define MYARRAY_H

int array_sum(int arr[], int size) {
    int total = 0;
    for (int i = 0; i < size; i++) {
        total += arr[i];
    }
    return total;
}

int array_sum_ptr(int* arr, int size) {
    int total = 0;
    for (int i = 0; i < size; i++) {
        total += *(arr + i);
    }
    return total;
}

int array_sum2d(int rows, int cols, int arr[][2]) {
    int total = 0;
    for (int i = 0; i < rows; i++) {
        for (int j = 0; j < cols; j++) {
            total += arr[i][j];
        }
    }
    return total;
}

int array_sum2d_ptr(int rows, int cols, int* arr) {
    int total = 0;
    int count = rows * cols;
    for (int i = 0; i < count; i++) {
        total += *(arr + i);
    }
    return total;
}

int jagged_array_sum(int* arr[], int sizes[], int row_count) {
    int total = 0;
    for (int i = 0; i < row_count; i++) {
        for (int j = 0; j < sizes[i]; j++) {
            total += arr[i][j];
        }
    }
    return total;
}

int jagged_array_sum_ptr(int** arr, int* sizes, int row_count) {
    int total = 0;
    for (int i = 0; i < row_count; i++) {
        int* row = *(arr + i);
        int row_size = *(sizes + i);
        for (int j = 0; j < row_size; j++) {
            total += *(row + j);
        }
    }
    return total;
}

#endif
