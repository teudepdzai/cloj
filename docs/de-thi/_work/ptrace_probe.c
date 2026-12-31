#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <signal.h>
#include <sys/ptrace.h>
#include <sys/wait.h>
#include <sys/user.h>
#include <sys/resource.h>
#include <errno.h>
#include <string.h>

int main(int argc, char **argv) {
    pid_t pid = fork();
    if (pid == 0) {
        struct rlimit lim = {1, 1}; // 1s CPU
        setrlimit(RLIMIT_CPU, &lim);
        ptrace(PTRACE_TRACEME, 0, NULL, NULL);
        freopen("/dev/null", "w", stdout);
        fprintf(stderr, "child execing\n");
        execlp("python3", "python3", "-c", "x=0\nwhile True:\n    x+=1\n", NULL);
        _exit(127);
    }
    int status;
    struct user_regs_struct reg;
    int first = 1;
    for (int i = 0; i < 200000; i++) {
        if (wait4(pid, &status, __WALL, NULL) < 0) { perror("wait4"); break; }
        if (WIFEXITED(status)) { printf("EXITED code=%d after %d stops\n", WEXITSTATUS(status), i); break; }
        if (WIFSIGNALED(status)) { printf("SIGNALED sig=%d (%s) after %d stops\n", WTERMSIG(status), strsignal(WTERMSIG(status)), i); break; }
        int stopsig = WSTOPSIG(status);
        int event = status >> 16;
        ptrace(PTRACE_GETREGS, pid, NULL, &reg);
        if (!(stopsig == (SIGTRAP | 0x80) && reg.orig_rax != (unsigned long long)-1)) {
            printf("STOP #%d status=0x%x WSTOPSIG=%d (0x%x) event=%d orig_rax=%lld rax=%lld\n",
                   i, status, stopsig, stopsig, event, (long long)reg.orig_rax, (long long)reg.rax);
        }
        int deliver = 0;
        if (first) {
            first = 0;
            ptrace(PTRACE_SETOPTIONS, pid, NULL, PTRACE_O_TRACESYSGOOD | PTRACE_O_TRACEEXIT);
            deliver = 0;
        } else if (stopsig == (SIGTRAP | 0x80)) {
            deliver = 0;
        } else if (stopsig == SIGTRAP && event != 0) {
            deliver = 0;
        } else {
            deliver = stopsig;
        }
        ptrace(PTRACE_SYSCALL, pid, NULL, deliver);
    }
    return 0;
}
