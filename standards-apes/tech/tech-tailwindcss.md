# Tech Standard: TailwindCSS

How to use TailwindCSS for styling in React Router projects.

## Overview

**TailwindCSS** is the primary styling solution for APES webapp projects. It provides:
- Utility-first CSS framework
- Design system consistency through configuration
- Type-safe styling with TypeScript
- Production optimization with PurgeCSS
- Dark mode support out of the box

## Configuration in React Router

### Installation

```bash
# Install TailwindCSS and dependencies
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

### Tailwind Config

```typescript
// tailwind.config.ts
import type { Config } from "tailwindcss";

export default {
  // Scan all app files for classes
  content: [
    "./app/**/*.{js,jsx,ts,tsx}",
  ],

  // Dark mode using class strategy
  darkMode: "class",

  theme: {
    extend: {
      // Custom colors (WynneTech brand colors as example)
      colors: {
        primary: {
          50: "#f0f9ff",
          100: "#e0f2fe",
          200: "#bae6fd",
          300: "#7dd3fc",
          400: "#38bdf8",
          500: "#0ea5e9", // Primary brand color
          600: "#0284c7",
          700: "#0369a1",
          800: "#075985",
          900: "#0c4a6e",
          950: "#082f49",
        },
        secondary: {
          50: "#fdf4ff",
          100: "#fae8ff",
          200: "#f5d0fe",
          300: "#f0abfc",
          400: "#e879f9",
          500: "#d946ef",
          600: "#c026d3",
          700: "#a21caf",
          800: "#86198f",
          900: "#701a75",
          950: "#4a044e",
        },
      },

      // Custom fonts
      fontFamily: {
        sans: ["Inter var", "sans-serif"],
        mono: ["JetBrains Mono", "monospace"],
      },

      // Custom spacing
      spacing: {
        18: "4.5rem",
        112: "28rem",
        128: "32rem",
      },

      // Custom animations
      animation: {
        "fade-in": "fadeIn 0.2s ease-in",
        "slide-up": "slideUp 0.3s ease-out",
      },

      keyframes: {
        fadeIn: {
          "0%": { opacity: "0" },
          "100%": { opacity: "1" },
        },
        slideUp: {
          "0%": { transform: "translateY(10px)", opacity: "0" },
          "100%": { transform: "translateY(0)", opacity: "1" },
        },
      },

      // Custom breakpoints
      screens: {
        xs: "475px",
        "3xl": "1920px",
      },
    },
  },

  plugins: [
    require("@tailwindcss/forms"),
    require("@tailwindcss/typography"),
    require("tailwindcss-animate"),
  ],
} satisfies Config;
```

### CSS Entry Point

```css
/* app/tailwind.css */
@tailwind base;
@tailwind components;
@tailwind utilities;

/* Custom base styles */
@layer base {
  :root {
    /* CSS variables for dynamic theming */
    --background: 0 0% 100%;
    --foreground: 222.2 84% 4.9%;
    --primary: 221.2 83.2% 53.3%;
    --primary-foreground: 210 40% 98%;
    --radius: 0.5rem;
  }

  .dark {
    --background: 222.2 84% 4.9%;
    --foreground: 210 40% 98%;
    --primary: 217.2 91.2% 59.8%;
    --primary-foreground: 222.2 84% 4.9%;
  }

  * {
    @apply border-border;
  }

  body {
    @apply bg-background text-foreground;
  }
}

/* Custom components */
@layer components {
  .btn-primary {
    @apply bg-primary text-primary-foreground hover:bg-primary/90 px-4 py-2 rounded-md font-medium transition-colors;
  }

  .card {
    @apply bg-white dark:bg-gray-800 rounded-lg border border-gray-200 dark:border-gray-700 shadow-sm;
  }

  .input {
    @apply border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-800 text-gray-900 dark:text-gray-100 rounded-md focus:ring-primary focus:border-primary;
  }
}

/* Custom utilities */
@layer utilities {
  .text-balance {
    text-wrap: balance;
  }

  .scrollbar-hide {
    -ms-overflow-style: none;
    scrollbar-width: none;
  }

  .scrollbar-hide::-webkit-scrollbar {
    display: none;
  }
}
```

### Import in Root

```typescript
// app/root.tsx
import type { LinksFunction } from "react-router";
import tailwindStyles from "./tailwind.css?url";

export const links: LinksFunction = () => [
  { rel: "stylesheet", href: tailwindStyles },
];

export default function App() {
  return (
    <html lang="en">
      <head>
        <meta charSet="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <Links />
      </head>
      <body>
        <Outlet />
        <Scripts />
      </body>
    </html>
  );
}
```

## Build Process Integration

### PostCSS Configuration

```javascript
// postcss.config.js
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
};
```

### Vite Configuration

```typescript
// vite.config.ts (if using Vite directly)
import { defineConfig } from "vite";
import tailwindcss from "tailwindcss";
import autoprefixer from "autoprefixer";

export default defineConfig({
  css: {
    postcss: {
      plugins: [tailwindcss(), autoprefixer()],
    },
  },
});
```

### Production Build

```bash
# Build automatically purges unused CSS
npm run build

# Output will only include classes actually used in code
# Typical size: ~10-20KB gzipped (vs 3MB+ full framework)
```

## Component Styling Patterns

### Basic Component

```typescript
// components/ProjectCard.tsx
interface ProjectCardProps {
  project: {
    name: string;
    description?: string;
    status: "active" | "completed" | "archived";
  };
}

export function ProjectCard({ project }: ProjectCardProps) {
  return (
    <div className="card p-6">
      <div className="flex items-start justify-between">
        <div>
          <h3 className="text-lg font-semibold text-gray-900 dark:text-gray-100">
            {project.name}
          </h3>
          {project.description && (
            <p className="mt-1 text-sm text-gray-600 dark:text-gray-400">
              {project.description}
            </p>
          )}
        </div>
        <StatusBadge status={project.status} />
      </div>
    </div>
  );
}
```

### Conditional Styling

```typescript
// components/StatusBadge.tsx
import { cn } from "@/lib/utils";

interface StatusBadgeProps {
  status: "active" | "completed" | "archived";
  className?: string;
}

export function StatusBadge({ status, className }: StatusBadgeProps) {
  return (
    <span
      className={cn(
        "inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium",
        {
          "bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-300":
            status === "active",
          "bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-300":
            status === "completed",
          "bg-gray-100 text-gray-800 dark:bg-gray-700 dark:text-gray-300":
            status === "archived",
        },
        className
      )}
    >
      {status}
    </span>
  );
}

// lib/utils.ts - cn utility for class merging
import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}
```

### Variant Patterns (with CVA)

```typescript
// components/Button.tsx
import { cva, type VariantProps } from "class-variance-authority";
import { cn } from "@/lib/utils";

const buttonVariants = cva(
  // Base styles
  "inline-flex items-center justify-center rounded-md font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50",
  {
    variants: {
      variant: {
        default:
          "bg-primary text-primary-foreground hover:bg-primary/90",
        destructive:
          "bg-red-500 text-white hover:bg-red-600",
        outline:
          "border border-gray-300 bg-transparent hover:bg-gray-100 dark:border-gray-600 dark:hover:bg-gray-800",
        ghost:
          "hover:bg-gray-100 dark:hover:bg-gray-800",
        link:
          "text-primary underline-offset-4 hover:underline",
      },
      size: {
        sm: "h-9 px-3 text-sm",
        md: "h-10 px-4 py-2",
        lg: "h-11 px-8 text-lg",
        icon: "h-10 w-10",
      },
    },
    defaultVariants: {
      variant: "default",
      size: "md",
    },
  }
);

interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement>,
    VariantProps<typeof buttonVariants> {}

export function Button({ className, variant, size, ...props }: ButtonProps) {
  return (
    <button
      className={cn(buttonVariants({ variant, size }), className)}
      {...props}
    />
  );
}

// Usage
<Button variant="destructive" size="sm">Delete</Button>
<Button variant="outline">Cancel</Button>
<Button size="lg">Submit</Button>
```

### Layout Components

```typescript
// components/Layout.tsx
export function Layout({ children }: { children: React.ReactNode }) {
  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900">
      {/* Header */}
      <header className="sticky top-0 z-50 bg-white dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex h-16 items-center justify-between">
            <Logo />
            <Navigation />
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {children}
      </main>

      {/* Footer */}
      <footer className="border-t border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800">
        <div className="container mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <p className="text-center text-sm text-gray-600 dark:text-gray-400">
            © 2024 {Product}. All rights reserved.
          </p>
        </div>
      </footer>
    </div>
  );
}
```

## Responsive Design

### Mobile-First Approach

```typescript
// Always start with mobile, then add breakpoints
export function ProjectGrid({ projects }: { projects: Project[] }) {
  return (
    <div className="
      grid gap-4
      grid-cols-1
      sm:grid-cols-2
      md:grid-cols-3
      lg:grid-cols-4
      xl:grid-cols-5
    ">
      {projects.map(project => (
        <ProjectCard key={project.id} project={project} />
      ))}
    </div>
  );
}

// Responsive text sizing
<h1 className="text-2xl sm:text-3xl md:text-4xl lg:text-5xl font-bold">
  Welcome to {Product}
</h1>

// Responsive padding/margin
<div className="px-4 sm:px-6 lg:px-8 py-4 sm:py-6 lg:py-8">
  Content
</div>

// Show/hide elements by breakpoint
<nav className="hidden md:block">Desktop Nav</nav>
<nav className="block md:hidden">Mobile Nav</nav>
```

### Container Patterns

```typescript
// Centered container with max width
<div className="container mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
  {/* Content automatically centered with responsive padding */}
</div>

// Full-width sections with constrained content
<section className="w-full bg-gray-100 dark:bg-gray-800">
  <div className="container mx-auto max-w-7xl px-4 py-12">
    <h2>Section Title</h2>
  </div>
</section>
```

## Custom Theme

### Design Tokens

```typescript
// tailwind.config.ts - Define design tokens
export default {
  theme: {
    extend: {
      colors: {
        // Brand colors
        brand: {
          primary: "#0ea5e9",
          secondary: "#d946ef",
        },
        // Semantic colors
        success: "#10b981",
        warning: "#f59e0b",
        error: "#ef4444",
        info: "#3b82f6",
      },
      spacing: {
        // Custom spacing scale
        "18": "4.5rem",
        "88": "22rem",
      },
      fontSize: {
        // Custom font sizes with line heights
        "2xs": ["0.625rem", { lineHeight: "0.75rem" }],
        "3xl": ["2rem", { lineHeight: "2.5rem" }],
      },
      borderRadius: {
        // Custom border radius
        "4xl": "2rem",
      },
    },
  },
};

// Usage in components
<div className="bg-brand-primary text-white rounded-4xl p-18">
  Custom themed card
</div>
```

### CSS Variables Integration

```css
/* app/tailwind.css */
@layer base {
  :root {
    /* Define as HSL for Tailwind opacity modifiers */
    --primary: 199 89% 48%; /* #0ea5e9 in HSL */
    --secondary: 292 84% 61%; /* #d946ef in HSL */

    /* Semantic colors */
    --success: 142 76% 36%;
    --error: 0 84% 60%;

    /* Component-specific variables */
    --card-bg: 0 0% 100%;
    --card-border: 214 32% 91%;
  }

  .dark {
    --primary: 199 89% 58%;
    --secondary: 292 84% 71%;
    --card-bg: 222 47% 11%;
    --card-border: 217 33% 17%;
  }
}
```

```typescript
// tailwind.config.ts - Map CSS variables to Tailwind
export default {
  theme: {
    extend: {
      colors: {
        primary: "hsl(var(--primary) / <alpha-value>)",
        secondary: "hsl(var(--secondary) / <alpha-value>)",
        success: "hsl(var(--success) / <alpha-value>)",
        error: "hsl(var(--error) / <alpha-value>)",
        card: {
          bg: "hsl(var(--card-bg) / <alpha-value>)",
          border: "hsl(var(--card-border) / <alpha-value>)",
        },
      },
    },
  },
};

// Usage with opacity
<div className="bg-primary/20 border-card-border">
  Themed card with opacity
</div>
```

## Dark Mode Support

### Class-Based Dark Mode

```typescript
// app/root.tsx - Dark mode provider
import { ThemeProvider } from "@/components/ThemeProvider";

export default function App() {
  return (
    <html lang="en" className="h-full">
      <body className="h-full">
        <ThemeProvider>
          <Outlet />
        </ThemeProvider>
      </body>
    </html>
  );
}

// components/ThemeProvider.tsx
import { createContext, useContext, useEffect, useState } from "react";

type Theme = "light" | "dark" | "system";

const ThemeContext = createContext<{
  theme: Theme;
  setTheme: (theme: Theme) => void;
}>({ theme: "system", setTheme: () => null });

export function ThemeProvider({ children }: { children: React.ReactNode }) {
  const [theme, setTheme] = useState<Theme>("system");

  useEffect(() => {
    const root = window.document.documentElement;
    root.classList.remove("light", "dark");

    if (theme === "system") {
      const systemTheme = window.matchMedia("(prefers-color-scheme: dark)")
        .matches
        ? "dark"
        : "light";
      root.classList.add(systemTheme);
    } else {
      root.classList.add(theme);
    }
  }, [theme]);

  return (
    <ThemeContext.Provider value={{ theme, setTheme }}>
      {children}
    </ThemeContext.Provider>
  );
}

export const useTheme = () => useContext(ThemeContext);
```

### Dark Mode Styles

```typescript
// Dark mode variants in components
<div className="
  bg-white dark:bg-gray-800
  text-gray-900 dark:text-gray-100
  border-gray-200 dark:border-gray-700
">
  Content adapts to theme
</div>

// Conditional rendering for dark mode
<div className="bg-gradient-to-r from-blue-500 to-purple-600 dark:from-blue-600 dark:to-purple-700">
  Gradient changes with theme
</div>
```

### Theme Toggle Component

```typescript
import { Moon, Sun } from "lucide-react";
import { useTheme } from "./ThemeProvider";

export function ThemeToggle() {
  const { theme, setTheme } = useTheme();

  return (
    <button
      onClick={() => setTheme(theme === "light" ? "dark" : "light")}
      className="relative inline-flex h-10 w-10 items-center justify-center rounded-md hover:bg-gray-100 dark:hover:bg-gray-800"
    >
      <Sun className="h-5 w-5 rotate-0 scale-100 transition-all dark:-rotate-90 dark:scale-0" />
      <Moon className="absolute h-5 w-5 rotate-90 scale-0 transition-all dark:rotate-0 dark:scale-100" />
      <span className="sr-only">Toggle theme</span>
    </button>
  );
}
```

## Production Optimization

### PurgeCSS (Automatic)

```typescript
// tailwind.config.ts - Content paths for purging
export default {
  content: [
    "./app/**/*.{js,jsx,ts,tsx}", // Scan all app files
    "./components/**/*.{js,jsx,ts,tsx}",
  ],
  // Only classes found in these files will be included in build
};

// Build output:
// Development: ~3MB (all classes)
// Production: ~10-20KB gzipped (only used classes)
```

### CSS Optimization

```bash
# Production build automatically:
# 1. Purges unused classes
# 2. Minifies CSS
# 3. Optimizes with cssnano
# 4. Compresses with gzip/brotli

npm run build
# Output: build/client/assets/tailwind-[hash].css (minified)
```

### Custom Safelist

```typescript
// tailwind.config.ts - Preserve dynamic classes
export default {
  safelist: [
    // Preserve classes that are generated dynamically
    "bg-red-500",
    "bg-green-500",
    "bg-blue-500",
    // Or use patterns
    {
      pattern: /bg-(red|green|blue)-(100|500|900)/,
      variants: ["hover", "dark"],
    },
  ],
};
```

## Best Practices

### Component Class Organization

```typescript
// ✅ Group related classes together
<button className="
  // Layout
  flex items-center justify-center
  // Sizing
  h-10 px-4
  // Spacing
  gap-2
  // Typography
  text-sm font-medium
  // Colors
  bg-primary text-white
  // Border & Radius
  rounded-md border border-transparent
  // Effects
  hover:bg-primary/90 transition-colors
  // States
  disabled:opacity-50 disabled:pointer-events-none
  // Responsive
  sm:h-11 sm:px-6
">
  Submit
</button>

// ❌ Avoid inline conditional classes - use cn() instead
<div className={`p-4 ${isActive ? 'bg-blue-500' : 'bg-gray-500'}`}>
  Bad pattern
</div>

// ✅ Use cn() utility for conditionals
<div className={cn(
  "p-4",
  isActive ? "bg-blue-500" : "bg-gray-500"
)}>
  Good pattern
</div>
```

### Extract Reusable Patterns

```css
/* app/tailwind.css - Custom components */
@layer components {
  .btn {
    @apply inline-flex items-center justify-center rounded-md font-medium transition-colors;
    @apply focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-2;
    @apply disabled:pointer-events-none disabled:opacity-50;
  }

  .btn-sm {
    @apply h-9 px-3 text-sm;
  }

  .btn-md {
    @apply h-10 px-4 py-2;
  }

  .input-field {
    @apply w-full rounded-md border border-gray-300 bg-white px-3 py-2;
    @apply focus:border-primary focus:ring-1 focus:ring-primary;
    @apply dark:border-gray-600 dark:bg-gray-800;
  }
}
```

## References

- TailwindCSS docs: https://tailwindcss.com/docs
- TailwindCSS config: https://tailwindcss.com/docs/configuration
- Dark mode: https://tailwindcss.com/docs/dark-mode
- Responsive design: https://tailwindcss.com/docs/responsive-design
- CVA (class-variance-authority): https://cva.style/docs
- clsx: https://github.com/lukeed/clsx
- tailwind-merge: https://github.com/dcastil/tailwind-merge
