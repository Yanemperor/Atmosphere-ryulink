// RyuLink power menu. Atmosphere determines the reboot target for this model.
#include <stdio.h>
#include <switch.h>

int main(void) {
    consoleInit(NULL);
    padConfigureInput(8, HidNpadStyleSet_NpadStandard);
    PadState pad;
    padInitializeAny(&pad);
    printf("\n  RyuLink  |  Power menu\n\n"
           "  [L] Power off      [R] Restart      [B] Back\n\n"
           "  Save your progress first. Press A to confirm your choice.\n");
    const u64 choices = HidNpadButton_L | HidNpadButton_R;
    u64 pending = 0;
    bool ready = false;
    while (appletMainLoop()) {
        padUpdate(&pad);
        u64 down = padGetButtonsDown(&pad);
        u64 held = padGetButtons(&pad);
        if (!ready) {
            ready = !(held & (choices | HidNpadButton_A));
        } else if (down & (HidNpadButton_B | HidNpadButton_Plus)) {
            break;
        } else if (down & choices) {
            pending = held & choices;
            if (pending == choices) pending = 0;
            ready = false;
            printf("\x1b[8;1H\x1b[2K  %s", !pending ? "Select L or R." :
                   pending == HidNpadButton_R ? "Restart?  A: Confirm   B: Exit" :
                                               "Power off?  A: Confirm   B: Exit");
        } else if (pending && (down & HidNpadButton_A)) {
            Result rc = spsmInitialize();
            if (R_SUCCEEDED(rc)) {
                rc = spsmShutdown(pending == HidNpadButton_R);
                spsmExit();
            }
            if (R_SUCCEEDED(rc)) break;
            printf("\x1b[8;1H\x1b[2K  Power request failed (0x%08x). B: Exit", rc);
            pending = 0;
        }
        consoleUpdate(NULL);
    }
    consoleExit(NULL);
    return 0;
}
