#ifndef EXAM_H
#define EXAM_H

#include <stdlib.h>

int sub(int a, int b) {
    return a - b;
}

int add(int a, int b) {
    return a + b;
}

typedef int (*_ii2i_fp)(int, int);

int string_len(const char* str) {
    if (str == nullptr) {
        return 0;
    }
    int len = 0;
    while (str[len] != '\0') {
        len++;
    }
    return len;
}

void str_cpy(const char* src, char* dest) {
    if (src == nullptr || dest == nullptr) {
        return;
    }
    int i = 0;
    while (src[i] != '\0') {
        dest[i] = src[i];
        i++;
    }
    dest[i] = '\0';
}

int char_count(const char* str, char target) {
    if (str == nullptr) {
        return 0;
    }
    int count = 0;
    for (int i = 0; str[i] != '\0'; i++) {
        if (str[i] == target) {
            count++;
        }
    }
    return count;
}

int longest_char_sequence(const char* str, char target) {
    if (str == nullptr) {
        return 0;
    }
    int best = 0;
    int current = 0;
    for (int i = 0; str[i] != '\0'; i++) {
        if (str[i] == target) {
            current++;
            if (current > best) {
                best = current;
            }
        } else {
            current = 0;
        }
    }
    return best;
}

int count_pattern(const char* text, const char* pattern) {
    if (text == nullptr || pattern == nullptr) {
        return 0;
    }
    int text_len = string_len(text);
    int pat_len = string_len(pattern);
    if (pat_len == 0 || pat_len > text_len) {
        return 0;
    }
    int count = 0;
    for (int i = 0; i <= text_len - pat_len; i++) {
        bool match = true;
        for (int j = 0; j < pat_len; j++) {
            if (text[i + j] != pattern[j]) {
                match = false;
                break;
            }
        }
        if (match) {
            count++;
        }
    }
    return count;
}

void apply(int count, const int* list1, const int* list2, _ii2i_fp fn, int* out) {
    if (list1 == nullptr || list2 == nullptr || fn == nullptr || out == nullptr) {
        return;
    }
    for (int i = 0; i < count; i++) {
        out[i] = fn(list1[i], list2[i]);
    }
}

typedef struct {
    char id[9];
    char name[30];
} student;

void change_student_id(student* s, const char* new_id) {
    if (s == nullptr || new_id == nullptr) {
        return;
    }
    str_cpy(new_id, s->id);
}

void change_student_name(student* s, const char* new_name) {
    if (s == nullptr || new_name == nullptr) {
        return;
    }
    str_cpy(new_name, s->name);
}

char* student_tostring(const student* s) {
    if (s == nullptr) {
        return nullptr;
    }
    int id_len = string_len(s->id);
    int name_len = string_len(s->name);
    char* result = (char*)malloc((size_t)(id_len + 1 + name_len + 1));
    if (result == nullptr) {
        return nullptr;
    }
    for (int i = 0; i < id_len; i++) {
        result[i] = s->id[i];
    }
    result[id_len] = ':';
    for (int i = 0; i < name_len; i++) {
        result[id_len + 1 + i] = s->name[i];
    }
    result[id_len + 1 + name_len] = '\0';
    return result;
}

student* create_student(const char* id, const char* name) {
    student* ps = (student*)malloc(sizeof(student));
    if (ps == nullptr) {
        return nullptr;
    }
    str_cpy(id, ps->id);
    str_cpy(name, ps->name);
    return ps;
}

char* get_std_ptr1(student* ps) {
    return &(ps->id[5]);
}

char* get_std_ptr2(student* ps) {
    return &(ps->name[3]);
}

#endif
