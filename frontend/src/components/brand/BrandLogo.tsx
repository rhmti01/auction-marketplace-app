import type { SVGProps } from "react";

export interface BrandLogoProps extends SVGProps<SVGSVGElement> {
  size?: number;
  title?: string;
}

/**
 * Mozayedeh Negar (مزایده نگار) icon-only brand mark (Figma node 30:545).
 * Shield + gavel silhouette in Navy (#0D2B59) and Auction Gold (#F59E0B), with no embedded text.
 */
export function BrandLogo({
  size = 36,
  title = "مزایده نگار",
  className,
  ...props
}: BrandLogoProps) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 64 64"
      width={size}
      height={size}
      role="img"
      aria-label={title}
      className={className}
      fill="none"
      {...props}
    >
      <title>{title}</title>
      {/* Outer shield */}
      <path
        d="M32 58C32 58 10 47.2 10 26V14.5L32 7L54 14.5V26C54 47.2 32 58 32 58Z"
        fill="#FFFFFF"
        stroke="#0D2B59"
        strokeWidth="3.5"
        strokeLinejoin="round"
      />
      {/* Inner gold shield */}
      <path
        d="M32 51.5C32 51.5 16 42.8 16 26.5V18.8L32 13.2L48 18.8V26.5C48 42.8 32 51.5 32 51.5Z"
        fill="#F59E0B"
      />
      {/* Gavel head */}
      <rect x="21" y="18" width="22" height="10" rx="3" fill="#0D2B59" />
      <rect x="18" y="16" width="5" height="14" rx="2" fill="#0D2B59" />
      <rect x="41" y="16" width="5" height="14" rx="2" fill="#0D2B59" />
      {/* Gavel handle */}
      <rect x="29.5" y="27" width="5" height="16" rx="1.5" fill="#0D2B59" />
      {/* Gavel base */}
      <rect x="21" y="42.5" width="22" height="4.5" rx="2" fill="#0D2B59" />
    </svg>
  );
}
