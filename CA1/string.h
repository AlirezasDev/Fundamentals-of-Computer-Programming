#ifndef MY_STRING_H
#define MY_STRING_H

int str_len(const char* str) {
    if (str == nullptr) {
        return 0;
    }
    int len = 0;
    while (str[len] != '\0') {
        len++;
    }
    return len;
}

bool str_compare(const char* s1, int size1, const char* s2, int size2) {
    if (s1 == nullptr || s2 == nullptr) {
        return s1 == s2;
    }
    int i = 0;
    while (i < size1 && i < size2) {
        if (s1[i] != s2[i]) {
            return false;
        }
        if (s1[i] == '\0') {
            return true;
        }
        i++;
    }
    return false;
}

bool str_copy(const char* src, int src_size, char* tgt, int tgt_size) {
    if (src == nullptr || tgt == nullptr) {
        return false;
    }
    int len = str_len(src);
    if (len >= src_size || len >= tgt_size) {
        return false;
    }
    for (int i = 0; i <= len; i++) {
        tgt[i] = src[i];
    }
    return true;
}

bool str_append(char* buf, int buf_size, const char* str) {
    if (buf == nullptr || str == nullptr) {
        return false;
    }
    int base_len = str_len(buf);
    int add_len = str_len(str);
    if (base_len + add_len >= buf_size) {
        return false;
    }
    for (int i = 0; i <= add_len; i++) {
        buf[base_len + i] = str[i];
    }
    return true;
}

#endif
