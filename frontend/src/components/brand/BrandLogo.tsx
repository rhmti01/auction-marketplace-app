import type { ImgHTMLAttributes } from "react";

export interface BrandLogoProps extends Omit<ImgHTMLAttributes<HTMLImageElement>, "src" | "alt"> {
  size?: number;
  title?: string;
}

/**
 * Mozayedeh Negar (مزایده نگار) exact icon-only brand mark (Figma node 30:545).
 * Shield + gavel mark in Navy (#0D2B59) and Auction Gold (#F59E0B), with no embedded text.
 */
export function BrandLogo({
  size = 36,
  title = "مزایده نگار",
  className,
  ...props
}: BrandLogoProps) {
  return (
    <img
      src="/brand/logo-mark.png"
      alt={title}
      width={size}
      height={size}
      decoding="async"
      className={className}
      {...props}
    />
  );
}
