// Marketplace author: @uilayout.contact; exact source: https://21st.dev/@uilayout.contact/components/stats-bento
// Marketplace MIT label verified 2026-12-26; see component-licenses and LICENSE-AUDIT-2026-12-26.md.

"use client";
import React from "react";

export const StatsBento = ({language="en"}:{language?:string}) => {
const fa=language==="fa"; const t=(a:string,b:string)=>fa?b:a;
  return (
    <section className="w-full flex flex-col justify-center">
      <div className="grid grid-cols-1 md:grid-cols-6 md:grid-rows-2 gap-4 max-w-7xl mx-auto">
        {/* Primary Stat */}
        <div className="md:col-span-3 md:row-span-2 bg-primary rounded-3xl p-6 sm:p-10 flex flex-col justify-between overflow-hidden relative">
          <div className="absolute bottom-0 left-0 right-0 top-0 bg-[repeating-linear-gradient(45deg,#808080_0px_1px,transparent_1px_10px)] opacity-30 mask-[radial-gradient(ellipse_80%_50%_at_100%_0%,#000_70%,transparent_110%)] pointer-events-none"></div>
          <div>
            <span className="inline-block px-3 py-1 bg-primary-foreground/10 rounded-full text-[10px] font-semibold text-primary-foreground/60 uppercase tracking-widest mb-6">
              {t("IDENTICAL RGBA PIXELS","پیکسل‌های RGBA یکسان")}
            </span>
            <h3 className="text-4xl sm:text-5xl tracking-tighter text-primary-foreground ">
              1,684,800
            </h3>
          </div>
          <p className="text-primary-foreground/60 text-sm max-w-xs">
            {t("All tested pixels; archived original and replay match byte-for-byte.","تمام پیکسل‌های آزموده؛ اصل و بازتولید بایت‌به‌بایت یکسان.")}
          </p>
        </div>

        {/* Secondary Stat A */}
        <div className="md:col-span-3 bg-muted rounded-3xl p-5 sm:p-8 border border-border flex items-center justify-between">
          <div>
            <p className="text-xs font-semibold uppercase tracking-widest text-muted-foreground mb-1">
              {t("ORIGINAL & REPLAY PNG","PNG اصلی و بازتولید")}
            </p>
            <p className="text-3xl text-foreground ">268,069 B</p>
          </div>
          <div className="flex gap-2 items-end h-8" aria-label="Equal byte count">
            {[100, 100].map((h, i) => (
              <div
                key={i}
                className="w-3 bg-primary rounded-full"
                style={{ height: `${h}%` }}
              />
            ))}
          </div>
        </div>

        {/* Tertiary Stat B */}
        <div className="md:col-span-1 bg-card rounded-3xl p-6 border border-border flex flex-col justify-center text-center">
          <p className="text-2xl text-foreground">2,349 B</p>
          <p className="text-xs font-semibold uppercase tracking-widest text-muted-foreground">
            {t("RECOVERED SVG","SVG بازیابی‌شده")}
          </p>
        </div>

        {/* Tertiary Stat C */}
        <div className="md:col-span-2 bg-muted rounded-3xl p-6 flex items-center gap-4">
          <div className="size-10 text-2xl rounded-full bg-background text-foreground flex items-center justify-center shrink-0 shadow-sm font-semibold">
            =
          </div>
          <div>
            <p className="text-sm text-foreground leading-none">1080 × 1560</p>
            <p className="text-xs font-semibold text-muted-foreground mt-1">
              {t("IMAGE DIMENSIONS","ابعاد تصویر")}
            </p>
          </div>
        </div>
      </div>
    </section>
  );
};

export default StatsBento;


