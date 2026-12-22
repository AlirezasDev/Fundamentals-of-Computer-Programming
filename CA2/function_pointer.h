#ifndef FUNCTION_POINTER_H
#define FUNCTION_POINTER_H

int _plus2(int a) { return a + 2; }
int _mult2(int a) { return a * 2; }
int _negate(int a) { return a * -1; }
int _add(int a, int b) { return a + b; }
int _sub(int a, int b) { return a - b; }
int _mul(int a, int b) { return a * b; }
int _div(int a, int b) { return a / b; }
int _max(int a, int b) { return a < b ? b : a; }
int _min(int a, int b) { return a < b ? a : b; }

void apply(int* pn, int (*pfn)(int)) {
    if (pn != nullptr && pfn != nullptr) {
        *pn = pfn(*pn);
    }
}

void apply2(int a, int b, int* pc, int (*pfn)(int, int)) {
    if (pc != nullptr && pfn != nullptr) {
        *pc = pfn(a, b);
    }
}

void apply_fn_list(int* pn, int (*fn_list[])(int), int count) {
    if (pn == nullptr || fn_list == nullptr) {
        return;
    }
    for (int i = 0; i < count; i++) {
        if (fn_list[i] != nullptr) {
            *pn = fn_list[i](*pn);
        }
    }
}

int (*get_func(char op))(int, int) {
    switch (op) {
        case '+': return _add;
        case '-': return _sub;
        case '*': return _mul;
        case '/': return _div;
        default:  return nullptr;
    }
}

typedef struct _self {
    int n;
    struct _self* (*f)(struct _self*);
} _self;

_self* self_func(_self* p) {
    if (p != nullptr) {
        p->n += 1;
    }
    return p;
}

#endif
