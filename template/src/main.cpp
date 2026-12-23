
#include "log.hpp"
#include "graphics.hpp"

#include <SDL3/SDL.h>
#include <cstdlib>
#include <cstdio>
#include <cstring>
#include <vector>

int main(int argc, char* argv[])
{
    if (SDL_Init(SDL_INIT_VIDEO | SDL_INIT_GAMEPAD) < 0)
    {
        SDL_Log("Erro ao iniciar SDL3: %s", SDL_GetError());
        return 1;
    }

    SDL_Log("================================");
    SDL_Log("       ROBLOX360 LAB");
    SDL_Log("================================");
    SDL_Log("Diagnostico inicial iniciado.");

    Graphics graphics;

    SDL_Log("Inicializando sistema grafico...");

    try
    {
        graphics.init();
    }
    catch (...)
    {
        SDL_Log("Falha ao inicializar Vulkan.");
        SDL_Quit();
        return 1;
    }

    SDL_Log("Sistema grafico inicializado.");

    bool running = true;
    SDL_Gamepad* gamepad = nullptr;

    while (running)
    {
        SDL_Event event;

        while (SDL_PollEvent(&event))
        {
            if (event.type == SDL_EVENT_QUIT)
                running = false;

            if (event.type == SDL_EVENT_GAMEPAD_ADDED)
            {
                if (!gamepad)
                    gamepad = SDL_OpenGamepad(event.gdevice.which);

                SDL_Log("Controle conectado.");
            }

            if (event.type == SDL_EVENT_GAMEPAD_REMOVED)
            {
                if (gamepad)
                {
                    SDL_CloseGamepad(gamepad);
                    gamepad = nullptr;
                }

                SDL_Log("Controle desconectado.");
            }

            if (event.type == SDL_EVENT_GAMEPAD_BUTTON_DOWN)
            {
                SDL_Log("Botao pressionado: %d",
                        event.gbutton.button);

                if (event.gbutton.button ==
                    SDL_GAMEPAD_BUTTON_START)
                    running = false;
            }
        }

        std::vector<float> vertices;
        graphics.draw(vertices);

        SDL_Delay(16);
    }

    if (gamepad)
        SDL_CloseGamepad(gamepad);

    SDL_Quit();

    return 0;
}
