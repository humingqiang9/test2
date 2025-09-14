#include <iostream>
#include <cassert>
#include "utils.h"

int main() {
    assert(square(2) == 4);
    assert(square(5) == 25);
    assert(square(0) == 0);
    std::cout << "All tests passed!" << std::endl;
    return 0;
}