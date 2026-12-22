#ifndef STRUCT_H
#define STRUCT_H

typedef struct {
    char name[50];
    float grade;
} _student;

_student* add_grade(_student* student, float amount) {
    if (student != nullptr) {
        student->grade += amount;
    }
    return student;
}

typedef struct {
    unsigned int A;
    unsigned int B;
    unsigned int C;
    unsigned int D;
} int_struct;

unsigned int* get_some_ptr(int_struct* s) {
    return (unsigned int*)(((char*)s) + 6);
}

typedef struct {
    unsigned int A;
    char B[6];
    unsigned int C;
    float D;
    unsigned int E;
} complex_struct;

unsigned long long* get_some_ptr2(complex_struct* s) {
    return (unsigned long long*)(((char*)s) + 6);
}

#endif
