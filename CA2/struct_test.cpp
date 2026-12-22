#define CATCH_CONFIG_MAIN
#include "catch.hpp"
#include "struct.h"

TEST_CASE("simple struct", "[struct]") {
    _student std = {"Zhila", 17.5};
    add_grade(&std, 0.5);
    REQUIRE(std.grade == 18);

    add_grade(&std, -1);
    REQUIRE(std.grade == 17);

    REQUIRE(19 == add_grade(&std, 2)->grade);
}

TEST_CASE("simple struct memory layout", "[struct]") {
    int_struct s = {.A = 0xaaaaaaaa, .B = 0xbbbbbbbb, .C = 0xcccccccc, .D = 0xdddddddd};
    unsigned int* ptr = get_some_ptr(&s);
    REQUIRE(*ptr == 0xccccbbbb);

    s.B = 0xffffffff;
    ptr = get_some_ptr(&s);
    REQUIRE(*ptr == 0xccccffff);

    s.C = 0xeeeeeeee;
    ptr = get_some_ptr(&s);
    REQUIRE(*ptr == 0xeeeeffff);
}

TEST_CASE("complex struct memory layout", "[struct]") {
    complex_struct s = {
        .A = 0xaaaaaaaa,
        .B = "AAAAA",
        .C = 0xcccccccc,
        .D = 1.19999993f,
        .E = 0xeeeeeeee
    };
    ((char*)&s)[10] = 0;
    ((char*)&s)[11] = 0;

    unsigned long long* ptr = get_some_ptr2(&s);
    REQUIRE(*ptr == 0xcccc000000414141ULL);

    ((char*)&s)[13] = (char)0x99;
    REQUIRE(*ptr == 0x99cc000000414141ULL);
    REQUIRE(s.C == 0xcccc99cc);

    s.C = 0xffffffff;
    REQUIRE(*ptr == 0xffff000000414141ULL);

    ((char*)&s)[6] = 0x42;
    REQUIRE(*ptr == 0xffff000000414142ULL);
    REQUIRE(s.B[2] == 'B');
}
