#include <iostream>

// Visit leaves from left to right, propagating the number of arrivals.
void print_leaf_states(int depth, int arrivals, bool& first) {
    if (depth == 1) {
        if (!first) {
            std::cout << ' ';
        }
        first = false;
        std::cout << (arrivals % 2);
        return;
    }
    print_leaf_states(depth - 1, (arrivals + 1) / 2, first);
    print_leaf_states(depth - 1, arrivals / 2, first);
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int depth, balls;
    if (!(std::cin >> depth >> balls)) {
        return 0;
    }

    int position = 1;
    int arrival_index = balls;
    for (int level = 1; level < depth; ++level) {
        // Odd-numbered arrivals go left; even-numbered arrivals go right.
        position = position * 2 + (arrival_index % 2 == 0);
        arrival_index = (arrival_index + 1) / 2;
    }
    std::cout << position << '\n';

    bool first = true;
    print_leaf_states(depth, balls, first);
    std::cout << '\n';
}
