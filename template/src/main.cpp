
#include "log.hpp"
#include "graphics.hpp"

#include <SDL3/SDL.h>
#include <vector>
#include <exception>

int main(int argc, char* argv[])
{
    (void)argc;
    (void)argv;

#ifdef __XSDK__
    if (SDL_Init(SDL_INIT_GAMEPAD | SDL_INIT_EVENTS) < 0)
#else
    if (SDL_Init(SDL_INIT_VIDEO | SDL_INIT_GAMEPAD | SDL_INIT_EVENTS) < 0)
#endif
    {
        APP_LOG("SDL initialization failed: %s", SDL_GetError());
        return 1;
    }

    APP_LOG("ROBLOX360 LAB");
    APP_LOG("Xbox 360 compatibility diagnostic");

    int result = 0;

    {
        Graphics graphics;

        try
        {
            graphics.init();
        }
        catch (const std::exception& error)
        {
            APP_LOG("Graphics initialization failed: %s", error.what());
            SDL_Quit();
            return 1;
        }

        bool running = true;
        SDL_Gamepad* gamepad = nullptr;

        while (running)
        {
            SDL_Event event;

            while (SDL_PollEvent(&event))
            {
                if (event.type == SDL_EVENT_QUIT)
                    running = false;

                if (event.type == SDL_EVENT_GAMEPAD_ADDED && !gamepad)
                {
                    gamepad = SDL_OpenGamepad(event.gdevice.which);

                    if (gamepad)
                        APP_LOG("Controller connected");
                }

                if (event.type == SDL_EVENT_GAMEPAD_REMOVED && gamepad)
                {
                    SDL_CloseGamepad(gamepad);
                    gamepad = nullptr;
                    APP_LOG("Controller disconnected");
                }

                if (event.type == SDL_EVENT_GAMEPAD_BUTTON_DOWN)
                {
                    if (event.gbutton.button == SDL_GAMEPAD_BUTTON_START)
                        running = false;
                }
            }

            std::vector<Vertex> vertices;

            text(vertices, "ROBLOX360 LAB", 80, 120, 8);
            text(vertices, "XBOX 360 DIAGNOSTIC", 80, 210, 5);
            text(vertices, "GRAPHICS TEST", 80, 290, 5);
            text(vertices, "CONTROLLER TEST", 80, 350, 5);
            text(vertices, "START TO EXIT", 80, 450, 5);

            graphics.draw(vertices);

            SDL_Delay(16);
        }

        if (gamepad)
            SDL_CloseGamepad(gamepad);
    }

    SDL_Quit();

    APP_LOG("Diagnostic closed");

    return result;
}
