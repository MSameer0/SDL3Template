#pragma once
#include <SDL3/SDL.h>
#include <string>
#include <SDL3_ttf/SDL_ttf.h>

namespace RendererUtils {
    inline void drawRect(SDL_Renderer* renderer, float x, float y, float w, float h, SDL_Color color, bool filled = true) {
        SDL_SetRenderDrawColor(renderer, color.r, color.g, color.b, color.a);
        SDL_FRect rect = { x, y, w, h };
        if (filled) {
            SDL_RenderFillRect(renderer, &rect);
        } else {
            SDL_RenderRect(renderer, &rect);
        }
    }

    inline void drawCircle(SDL_Renderer* renderer, float centerX, float centerY, float radius, SDL_Color color) {
        SDL_SetRenderDrawColor(renderer, color.r, color.g, color.b, color.a);
        
        for (int w = 0; w < radius * 2; w++) {
            for (int h = 0; h < radius * 2; h++) {
                float dx = radius - w;
                float dy = radius - h;
                if ((dx * dx + dy * dy) <= (radius * radius)) {
                    SDL_RenderPoint(renderer, centerX + dx, centerY + dy);
                }
            }
        }
    }

    inline void drawText(SDL_Renderer* renderer, TTF_Font* font, const std::string& text, float x, float y, SDL_Color color) {
        if (text.empty()) return;

        if (font) {
            // Use TTF if font is provided
            SDL_Surface* surface = TTF_RenderText_Blended(font, text.c_str(), 0, color);
            if (surface) {
                SDL_Texture* texture = SDL_CreateTextureFromSurface(renderer, surface);
                if (texture) {
                    SDL_FRect dstRect = { x, y, (float)surface->w, (float)surface->h };
                    SDL_RenderTexture(renderer, texture, nullptr, &dstRect);
                    SDL_DestroyTexture(texture);
                }
                SDL_DestroySurface(surface);
            }
        } else {
            // FALLBACK: Use SDL3's built-in 8x8 debug font (No file required!)
            SDL_SetRenderDrawColor(renderer, color.r, color.g, color.b, color.a);
            // We scale it up slightly (2.0f) so it's readable in 1080p
            SDL_SetRenderScale(renderer, 3.0f, 3.0f);
            SDL_RenderDebugText(renderer, x / 3.0f, y / 3.0f, text.c_str());
            SDL_SetRenderScale(renderer, 1.0f, 1.0f); // Reset scale
        }
    }
}
