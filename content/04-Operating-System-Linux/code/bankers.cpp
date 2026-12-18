// Banker's algorithm: safety check + resource-request check.
// Data = the "Full worked example" in notes/10-bankers-algorithm.md
// (5 processes P0..P4, resource types A B C, total = 10 5 7).
//
// Compile and run:
//   g++ -std=c++17 bankers.cpp -o bankers && ./bankers
//
// Every comparison is printed, so the output can be read side by side with the note.

#include <iostream>
#include <vector>
#include <string>
using namespace std;

const int N = 5;  // number of processes
const int M = 3;  // number of resource types (A, B, C)

typedef vector<int> Vec;            // one row: A B C
typedef vector<Vec> Matrix;         // N rows

string show(const Vec& v) {
    string s = "(";
    for (int j = 0; j < M; j++) {
        s += to_string(v[j]);
        if (j < M - 1) s += ",";
    }
    return s + ")";
}

// a <= b for every resource type?
bool lessOrEqual(const Vec& a, const Vec& b) {
    for (int j = 0; j < M; j++)
        if (a[j] > b[j]) return false;
    return true;
}

void printTable(const Matrix& alloc, const Matrix& maxm, const Matrix& need, const Vec& avail) {
    cout << "      Allocation   Max       Need\n";
    for (int i = 0; i < N; i++)
        cout << "  P" << i << "  " << show(alloc[i]) << "      " << show(maxm[i])
             << "   " << show(need[i]) << "\n";
    cout << "  Available = " << show(avail) << "\n\n";
}

// ---------------- Safety algorithm ----------------
// 1. Work = Available, Finish[i] = false for all i
// 2. Find i with Finish[i] == false and Need[i] <= Work
// 3. Work = Work + Allocation[i], Finish[i] = true, go to step 2
// 4. Safe if every Finish[i] is true
//
// How "find i" is done here: scan P0..P4 in order (one "pass").
// Every process that fits in the pass is finished at once, and the scan
// continues from the next process, not from P0. When a pass ends, start a
// new pass from P0. Stop when a whole pass finishes nobody.
bool isSafe(const Matrix& alloc, const Matrix& need, const Vec& avail) {
    Vec work = avail;                       // step 1
    vector<bool> finish(N, false);
    vector<int> safeSeq;

    cout << "  Work = " << show(work) << "\n";
    int pass = 1;
    bool progress = true;
    while (progress && (int)safeSeq.size() < N) {
        progress = false;
        cout << "  -- pass " << pass++ << " --\n";
        for (int i = 0; i < N; i++) {
            if (finish[i]) continue;        // already done, skip silently
            cout << "  P" << i << ": Need " << show(need[i]) << " <= Work " << show(work) << " ? ";
            if (lessOrEqual(need[i], work)) {          // step 2
                Vec old = work;
                for (int j = 0; j < M; j++)            // step 3: add ALLOCATION, not Need
                    work[j] += alloc[i][j];
                finish[i] = true;
                safeSeq.push_back(i);
                progress = true;
                cout << "YES -> Work = " << show(old) << " + Alloc " << show(alloc[i])
                     << " = " << show(work) << "\n";
            } else {
                cout << "no\n";
            }
        }
    }

    // step 4
    if ((int)safeSeq.size() == N) {
        cout << "  SAFE. Safe sequence: <";
        for (int k = 0; k < N; k++) cout << "P" << safeSeq[k] << (k < N - 1 ? ", " : "");
        cout << ">   (final Work " << show(work) << " = total)\n";
        return true;
    }
    cout << "  UNSAFE. No remaining process fits in Work " << show(work) << "\n";
    return false;
}

// ---------------- Resource-request algorithm ----------------
// Changes the state only if the request is granted.
bool request(int p, const Vec& req, Matrix& alloc, Matrix& need, Vec& avail) {
    cout << "P" << p << " requests " << show(req) << "\n";

    // step 1: Request <= Need ?
    if (!lessOrEqual(req, need[p])) {
        cout << "  Request > Need " << show(need[p]) << " -> ERROR (asked more than its max)\n\n";
        return false;
    }
    cout << "  Step 1: Request <= Need " << show(need[p]) << "  OK\n";

    // step 2: Request <= Available ?
    if (!lessOrEqual(req, avail)) {
        cout << "  Step 2: Request <= Available " << show(avail)
             << " ? NO -> P" << p << " must WAIT (resources not free)\n\n";
        return false;
    }
    cout << "  Step 2: Request <= Available " << show(avail) << "  OK\n";

    // step 3: pretend to allocate (work on copies, so the old state stays safe)
    Vec newAvail = avail;
    Matrix newAlloc = alloc, newNeed = need;
    for (int j = 0; j < M; j++) {
        newAvail[j]    -= req[j];
        newAlloc[p][j] += req[j];
        newNeed[p][j]  -= req[j];
    }
    cout << "  Step 3: pretend -> Available " << show(newAvail) << ", Alloc P" << p << " "
         << show(newAlloc[p]) << ", Need P" << p << " " << show(newNeed[p]) << "\n";

    // step 4: safety check on the pretended state
    cout << "  Step 4: safety check\n";
    if (isSafe(newAlloc, newNeed, newAvail)) {
        avail = newAvail; alloc = newAlloc; need = newNeed;   // make it real
        cout << "  => GRANTED\n\n";
        return true;
    }
    cout << "  => DENIED, P" << p << " waits, old state kept\n\n";
    return false;
}

int main() {
    Vec total = {10, 5, 7};

    Matrix alloc = {
        {0, 1, 0},   // P0
        {2, 0, 0},   // P1
        {3, 0, 2},   // P2
        {2, 1, 1},   // P3
        {0, 0, 2},   // P4
    };
    Matrix maxm = {
        {7, 5, 3},
        {3, 2, 2},
        {9, 0, 2},
        {2, 2, 2},
        {4, 3, 3},
    };

    // Need = Max - Allocation
    Matrix need(N, Vec(M));
    for (int i = 0; i < N; i++)
        for (int j = 0; j < M; j++)
            need[i][j] = maxm[i][j] - alloc[i][j];

    // Available = Total - column sums of Allocation
    Vec avail = total;
    for (int i = 0; i < N; i++)
        for (int j = 0; j < M; j++)
            avail[j] -= alloc[i][j];

    cout << "===== Initial state =====\n";
    printTable(alloc, maxm, need, avail);

    cout << "===== Is the initial state safe? =====\n";
    isSafe(alloc, need, avail);
    cout << "\n";

    cout << "===== Request 1 =====\n";
    request(1, {1, 0, 2}, alloc, need, avail);   // granted

    cout << "State after request 1:\n";
    printTable(alloc, maxm, need, avail);

    cout << "===== Request 2 (after request 1) =====\n";
    request(4, {3, 3, 0}, alloc, need, avail);   // must wait: A 3 > 2

    cout << "===== Request 3 (after request 1) =====\n";
    request(0, {0, 2, 0}, alloc, need, avail);   // unsafe -> denied

    return 0;
}
