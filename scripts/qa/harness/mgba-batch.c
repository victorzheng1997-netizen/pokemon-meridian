#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include <mgba/core/core.h>
#include <mgba/core/log.h>
#include <mgba/internal/gba/gba.h>
#include <mgba-util/vfs.h>

enum { WIDTH = 240, HEIGHT = 160 };
static color_t pixels[HEIGHT][WIDTH];

static int Capture(const char *path)
{
    FILE *file = fopen(path, "wb");
    if (!file)
        return 0;

    fprintf(file, "P6\n%d %d\n255\n", WIDTH, HEIGHT);
    for (int y = 0; y < HEIGHT; y++)
    {
        for (int x = 0; x < WIDTH; x++)
        {
            color_t pixel = pixels[y][x];
            fputc(pixel & 255, file);
            fputc((pixel >> 8) & 255, file);
            fputc((pixel >> 16) & 255, file);
        }
    }
    return fclose(file) == 0;
}

static void Step(struct mCore *core, unsigned keys, unsigned frames)
{
    core->setKeys(core, keys);
    for (unsigned frame = 0; frame < frames; frame++)
        core->runFrame(core);
}

static void Quiet(struct mLogger *logger, int category, enum mLogLevel level,
                  const char *format, va_list args)
{
    (void)logger;
    (void)category;
    (void)level;
    (void)format;
    (void)args;
}

int main(int argc, char **argv)
{
    if (argc != 3)
        return 2;

    struct mLogger logger = { .log = Quiet };
    mLogSetDefaultLogger(&logger);
    struct mCore *core = mCoreFind(argv[1]);
    if (!core || !core->init(core))
        return 3;
    mCoreInitConfig(core, NULL);
    core->setVideoBuffer(core, &pixels[0][0], WIDTH);

    if (!mCoreLoadFile(core, argv[1]))
        return 4;
    struct VFile *save = VFileOpen(argv[2], O_RDWR);
    if (!save || !core->loadSave(core, save))
        return 5;

    // January 1, 2025 at noon UTC, in milliseconds. Set TZ=UTC when launching.
    core->rtc.override = RTC_FIXED;
    core->rtc.value = 1735732800000LL;
    core->reset(core);

    mCoreConfigSetIntValue(&core->config, "frameskip", 1000000);
    core->reloadConfigOption(core, "frameskip", &core->config);

    size_t stateSize = core->stateSize(core);
    void *state = malloc(stateSize);
    if (!state)
    {
        core->deinit(core);
        return 6;
    }

    int hasState = 0;
    char line[1024], path[1000];
    unsigned address, count, keys, frames, pause;
    puts("ready");
    fflush(stdout);
    int result = 0;
    while (fgets(line, sizeof line, stdin))
    {
        if (sscanf(line, "run %x %u", &keys, &frames) == 2)
            Step(core, keys, frames);
        else if (sscanf(line, "press %x %u %u", &keys, &count, &pause) == 3)
        {
            for (unsigned i = 0; i < count; i++)
            {
                Step(core, keys, 1);
                Step(core, 0, pause);
            }
        }
        else if (sscanf(line, "read %x %u", &address, &count) == 2)
        {
            for (unsigned i = 0; i < count; i++)
                printf("%02x", core->busRead8(core, address + i));
            putchar('\n');
        }
        else if (strncmp(line, "write ", 6) == 0)
        {
            unsigned value;
            if (sscanf(line + 6, "%x %u %x", &address, &count, &value) != 3
                || (count != 1 && count != 2 && count != 4)
                || (address % count)
                || !((address >= 0x02000000 && address <= 0x02040000 - count)
                     || (address >= 0x03000000 && address <= 0x03008000 - count)))
            {
                result = 10;
                break;
            }
            if (count == 1)
                core->busWrite8(core, address, value);
            else if (count == 2)
                core->busWrite16(core, address, value);
            else
                core->busWrite32(core, address, value);
        }
        else if (sscanf(line, "capture %999[^\n]", path) == 1)
        {
            mCoreConfigSetIntValue(&core->config, "frameskip", 0);
            core->reloadConfigOption(core, "frameskip", &core->config);
            ((struct GBA *) core->board)->video.frameskipCounter = 0;
            Step(core, 0, 2);
            if (!Capture(path))
            {
                result = 6;
                break;
            }
            mCoreConfigSetIntValue(&core->config, "frameskip", 1000000);
            core->reloadConfigOption(core, "frameskip", &core->config);
        }
        else if (strcmp(line, "save\n") == 0)
        {
            if (!(hasState = core->saveState(core, state)))
            {
                result = 8;
                break;
            }
        }
        else if (strcmp(line, "load\n") == 0)
        {
            if (!hasState || !core->loadState(core, state))
            {
                result = 9;
                break;
            }
        }
        else if (strcmp(line, "quit\n") == 0)
            break;
        else
        {
            result = 7;
            break;
        }
        puts("done");
        fflush(stdout);
    }
    free(state);
    core->deinit(core);
    return result;
}
