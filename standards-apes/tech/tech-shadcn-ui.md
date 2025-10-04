# Tech Standard: shadcn/ui Component Library

How to use shadcn/ui component library in React Router projects.

## Overview

**shadcn/ui** is the primary component library for APES webapp projects. Unlike traditional component libraries, shadcn/ui provides:
- Copy-paste components (not npm package dependencies)
- Full source code ownership and customization
- Built on Radix UI primitives for accessibility
- Styled with TailwindCSS for design flexibility
- TypeScript support out of the box

**Philosophy**: You own the code. Components are copied into your project where you can modify them freely.

## Installation in React Router

### Initial Setup

```bash
# Initialize shadcn/ui in your project
npx shadcn@latest init

# Interactive prompts:
# ✔ Would you like to use TypeScript? yes
# ✔ Which style would you like to use? Default
# ✔ Which color would you like to use as base color? Slate
# ✔ Where is your global CSS file? app/tailwind.css
# ✔ Would you like to use CSS variables for colors? yes
# ✔ Where is your tailwind.config.ts located? tailwind.config.ts
# ✔ Configure the import alias for components: @/components
# ✔ Configure the import alias for utils: @/lib/utils
```

### Project Structure

```bash
# After initialization:
app/
├── components/
│   └── ui/              # shadcn/ui components (owned by you)
│       ├── button.tsx
│       ├── card.tsx
│       └── ...
├── lib/
│   └── utils.ts         # cn() utility
└── tailwind.css         # Updated with CSS variables
```

### Configuration Files Updated

```typescript
// components.json - shadcn/ui config
{
  "$schema": "https://ui.shadcn.com/schema.json",
  "style": "default",
  "rsc": false,
  "tsx": true,
  "tailwind": {
    "config": "tailwind.config.ts",
    "css": "app/tailwind.css",
    "baseColor": "slate",
    "cssVariables": true
  },
  "aliases": {
    "components": "@/components",
    "utils": "@/lib/utils"
  }
}
```

```css
/* app/tailwind.css - CSS variables added */
@layer base {
  :root {
    --background: 0 0% 100%;
    --foreground: 222.2 84% 4.9%;

    --card: 0 0% 100%;
    --card-foreground: 222.2 84% 4.9%;

    --popover: 0 0% 100%;
    --popover-foreground: 222.2 84% 4.9%;

    --primary: 222.2 47.4% 11.2%;
    --primary-foreground: 210 40% 98%;

    --secondary: 210 40% 96.1%;
    --secondary-foreground: 222.2 47.4% 11.2%;

    --muted: 210 40% 96.1%;
    --muted-foreground: 215.4 16.3% 46.9%;

    --accent: 210 40% 96.1%;
    --accent-foreground: 222.2 47.4% 11.2%;

    --destructive: 0 84.2% 60.2%;
    --destructive-foreground: 210 40% 98%;

    --border: 214.3 31.8% 91.4%;
    --input: 214.3 31.8% 91.4%;
    --ring: 222.2 84% 4.9%;

    --radius: 0.5rem;
  }

  .dark {
    --background: 222.2 84% 4.9%;
    --foreground: 210 40% 98%;

    --card: 222.2 84% 4.9%;
    --card-foreground: 210 40% 98%;

    --popover: 222.2 84% 4.9%;
    --popover-foreground: 210 40% 98%;

    --primary: 210 40% 98%;
    --primary-foreground: 222.2 47.4% 11.2%;

    --secondary: 217.2 32.6% 17.5%;
    --secondary-foreground: 210 40% 98%;

    --muted: 217.2 32.6% 17.5%;
    --muted-foreground: 215 20.2% 65.1%;

    --accent: 217.2 32.6% 17.5%;
    --accent-foreground: 210 40% 98%;

    --destructive: 0 62.8% 30.6%;
    --destructive-foreground: 210 40% 98%;

    --border: 217.2 32.6% 17.5%;
    --input: 217.2 32.6% 17.5%;
    --ring: 212.7 26.8% 83.9%;
  }
}
```

## Adding Components

### Install Individual Components

```bash
# Add specific components as needed
npx shadcn@latest add button
npx shadcn@latest add card
npx shadcn@latest add input
npx shadcn@latest add dialog
npx shadcn@latest add form
npx shadcn@latest add table
npx shadcn@latest add dropdown-menu

# Or add multiple at once
npx shadcn@latest add button card input dialog form
```

### Component Files

```typescript
// app/components/ui/button.tsx (example)
import * as React from "react";
import { Slot } from "@radix-ui/react-slot";
import { cva, type VariantProps } from "class-variance-authority";
import { cn } from "@/lib/utils";

const buttonVariants = cva(
  "inline-flex items-center justify-center rounded-md text-sm font-medium ring-offset-background transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50",
  {
    variants: {
      variant: {
        default: "bg-primary text-primary-foreground hover:bg-primary/90",
        destructive:
          "bg-destructive text-destructive-foreground hover:bg-destructive/90",
        outline:
          "border border-input bg-background hover:bg-accent hover:text-accent-foreground",
        secondary:
          "bg-secondary text-secondary-foreground hover:bg-secondary/80",
        ghost: "hover:bg-accent hover:text-accent-foreground",
        link: "text-primary underline-offset-4 hover:underline",
      },
      size: {
        default: "h-10 px-4 py-2",
        sm: "h-9 rounded-md px-3",
        lg: "h-11 rounded-md px-8",
        icon: "h-10 w-10",
      },
    },
    defaultVariants: {
      variant: "default",
      size: "default",
    },
  }
);

export interface ButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement>,
    VariantProps<typeof buttonVariants> {
  asChild?: boolean;
}

const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant, size, asChild = false, ...props }, ref) => {
    const Comp = asChild ? Slot : "button";
    return (
      <Comp
        className={cn(buttonVariants({ variant, size, className }))}
        ref={ref}
        {...props}
      />
    );
  }
);
Button.displayName = "Button";

export { Button, buttonVariants };
```

## Component Customization

### Modifying Components

```typescript
// app/components/ui/button.tsx - Add custom variants
const buttonVariants = cva(
  "inline-flex items-center justify-center rounded-md text-sm font-medium...",
  {
    variants: {
      variant: {
        default: "bg-primary text-primary-foreground hover:bg-primary/90",
        destructive: "bg-destructive text-destructive-foreground hover:bg-destructive/90",
        outline: "border border-input bg-background hover:bg-accent",

        // ✅ Add custom variant
        success: "bg-green-500 text-white hover:bg-green-600",
        warning: "bg-yellow-500 text-white hover:bg-yellow-600",
      },
      size: {
        default: "h-10 px-4 py-2",
        sm: "h-9 rounded-md px-3",
        lg: "h-11 rounded-md px-8",

        // ✅ Add custom size
        xs: "h-8 rounded px-2 text-xs",
        xl: "h-12 rounded-lg px-10 text-lg",
      },
    },
  }
);

// Usage with custom variants
<Button variant="success" size="xs">Save</Button>
<Button variant="warning" size="xl">Warning</Button>
```

### Extending Components

```typescript
// app/components/ProjectButton.tsx - Domain-specific extension
import { Button, ButtonProps } from "@/components/ui/button";
import { Loader2 } from "lucide-react";

interface ProjectButtonProps extends ButtonProps {
  isLoading?: boolean;
  projectStatus?: "active" | "archived";
}

export function ProjectButton({
  isLoading,
  projectStatus,
  children,
  ...props
}: ProjectButtonProps) {
  return (
    <Button
      disabled={isLoading || projectStatus === "archived"}
      {...props}
    >
      {isLoading && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
      {children}
    </Button>
  );
}

// Usage
<ProjectButton isLoading={isPending} projectStatus={project.status}>
  Update Project
</ProjectButton>
```

## Theming with TailwindCSS

### Custom Color Scheme

```typescript
// tailwind.config.ts - Override shadcn/ui colors
export default {
  theme: {
    extend: {
      colors: {
        // Override shadcn/ui defaults with your brand colors
        primary: {
          DEFAULT: "hsl(var(--primary))",
          foreground: "hsl(var(--primary-foreground))",
        },
        // Add custom semantic colors
        success: {
          DEFAULT: "hsl(142 76% 36%)",
          foreground: "hsl(0 0% 100%)",
        },
        warning: {
          DEFAULT: "hsl(38 92% 50%)",
          foreground: "hsl(0 0% 100%)",
        },
      },
    },
  },
};
```

### CSS Variable Theming

```css
/* app/tailwind.css - Custom theme variables */
@layer base {
  :root {
    /* Override primary color */
    --primary: 199 89% 48%; /* Your brand blue */
    --primary-foreground: 0 0% 100%;

    /* Custom semantic colors */
    --success: 142 76% 36%;
    --success-foreground: 0 0% 100%;

    --warning: 38 92% 50%;
    --warning-foreground: 0 0% 100%;
  }

  .dark {
    --primary: 199 89% 58%;
    --success: 142 76% 46%;
    --warning: 38 92% 60%;
  }
}
```

### Per-Component Customization

```typescript
// app/components/ui/card.tsx - Customize card appearance
export function Card({ className, ...props }: React.HTMLAttributes<HTMLDivElement>) {
  return (
    <div
      className={cn(
        // Original styling
        "rounded-lg border bg-card text-card-foreground shadow-sm",
        // Add custom styling
        "hover:shadow-md transition-shadow duration-200",
        className
      )}
      {...props}
    />
  );
}
```

## Common Components

### Button Examples

```typescript
import { Button } from "@/components/ui/button";
import { Loader2, Trash2, Plus } from "lucide-react";

// Basic variants
<Button>Default</Button>
<Button variant="destructive">Delete</Button>
<Button variant="outline">Cancel</Button>
<Button variant="ghost">Ghost</Button>
<Button variant="link">Link Style</Button>

// Sizes
<Button size="sm">Small</Button>
<Button size="default">Default</Button>
<Button size="lg">Large</Button>
<Button size="icon"><Trash2 className="h-4 w-4" /></Button>

// With icons
<Button>
  <Plus className="mr-2 h-4 w-4" />
  Add Project
</Button>

// Loading state
<Button disabled>
  <Loader2 className="mr-2 h-4 w-4 animate-spin" />
  Please wait
</Button>

// As Link (using React Router)
import { Link } from "react-router";

<Button asChild>
  <Link to="/projects/new">New Project</Link>
</Button>
```

### Card Examples

```typescript
import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { Button } from "@/components/ui/button";

<Card>
  <CardHeader>
    <CardTitle>Project Dashboard</CardTitle>
    <CardDescription>Manage your projects and tasks</CardDescription>
  </CardHeader>
  <CardContent>
    <p>You have 5 active projects</p>
  </CardContent>
  <CardFooter className="flex justify-between">
    <Button variant="outline">Cancel</Button>
    <Button>View All</Button>
  </CardFooter>
</Card>
```

### Dialog (Modal) Examples

```typescript
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

<Dialog>
  <DialogTrigger asChild>
    <Button>Create Project</Button>
  </DialogTrigger>
  <DialogContent>
    <DialogHeader>
      <DialogTitle>Create New Project</DialogTitle>
      <DialogDescription>
        Add a new project to your workspace.
      </DialogDescription>
    </DialogHeader>
    <div className="grid gap-4 py-4">
      <div className="grid gap-2">
        <Label htmlFor="name">Project Name</Label>
        <Input id="name" placeholder="Enter project name" />
      </div>
      <div className="grid gap-2">
        <Label htmlFor="description">Description</Label>
        <Input id="description" placeholder="Enter description" />
      </div>
    </div>
    <DialogFooter>
      <Button type="submit">Create Project</Button>
    </DialogFooter>
  </DialogContent>
</Dialog>
```

### Form Examples

```typescript
import { zodResolver } from "@hookform/resolvers/zod";
import { useForm } from "react-hook-form";
import { z } from "zod";
import { Button } from "@/components/ui/button";
import {
  Form,
  FormControl,
  FormDescription,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from "@/components/ui/form";
import { Input } from "@/components/ui/input";

const formSchema = z.object({
  projectName: z.string().min(1, "Project name is required").max(100),
  description: z.string().max(500).optional(),
});

export function ProjectForm() {
  const form = useForm<z.infer<typeof formSchema>>({
    resolver: zodResolver(formSchema),
    defaultValues: {
      projectName: "",
      description: "",
    },
  });

  function onSubmit(values: z.infer<typeof formSchema>) {
    console.log(values);
  }

  return (
    <Form {...form}>
      <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-6">
        <FormField
          control={form.control}
          name="projectName"
          render={({ field }) => (
            <FormItem>
              <FormLabel>Project Name</FormLabel>
              <FormControl>
                <Input placeholder="Enter project name" {...field} />
              </FormControl>
              <FormDescription>
                This will be the display name for your project.
              </FormDescription>
              <FormMessage />
            </FormItem>
          )}
        />

        <FormField
          control={form.control}
          name="description"
          render={({ field }) => (
            <FormItem>
              <FormLabel>Description</FormLabel>
              <FormControl>
                <Input placeholder="Enter description" {...field} />
              </FormControl>
              <FormMessage />
            </FormItem>
          )}
        />

        <Button type="submit">Create Project</Button>
      </form>
    </Form>
  );
}
```

### Dropdown Menu Examples

```typescript
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuLabel,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";
import { Button } from "@/components/ui/button";
import { MoreHorizontal } from "lucide-react";

<DropdownMenu>
  <DropdownMenuTrigger asChild>
    <Button variant="ghost" size="icon">
      <MoreHorizontal className="h-4 w-4" />
    </Button>
  </DropdownMenuTrigger>
  <DropdownMenuContent align="end">
    <DropdownMenuLabel>Actions</DropdownMenuLabel>
    <DropdownMenuSeparator />
    <DropdownMenuItem>Edit</DropdownMenuItem>
    <DropdownMenuItem>Duplicate</DropdownMenuItem>
    <DropdownMenuSeparator />
    <DropdownMenuItem className="text-destructive">
      Delete
    </DropdownMenuItem>
  </DropdownMenuContent>
</DropdownMenu>
```

### Table Examples

```typescript
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table";

<Table>
  <TableHeader>
    <TableRow>
      <TableHead>Project Name</TableHead>
      <TableHead>Status</TableHead>
      <TableHead>Created</TableHead>
      <TableHead className="text-right">Actions</TableHead>
    </TableRow>
  </TableHeader>
  <TableBody>
    {projects.map((project) => (
      <TableRow key={project.id}>
        <TableCell className="font-medium">{project.name}</TableCell>
        <TableCell>{project.status}</TableCell>
        <TableCell>{project.createdAt.toLocaleDateString()}</TableCell>
        <TableCell className="text-right">
          <Button variant="ghost" size="sm">Edit</Button>
        </TableCell>
      </TableRow>
    ))}
  </TableBody>
</Table>
```

## Accessibility

### Built-in Accessibility

shadcn/ui components are built on Radix UI primitives, which provide:

- **Keyboard Navigation**: Full keyboard support (Tab, Enter, Escape, Arrow keys)
- **Screen Reader Support**: Proper ARIA labels and roles
- **Focus Management**: Automatic focus trapping in modals/dialogs
- **High Contrast**: Works with high contrast modes

### Best Practices

```typescript
// ✅ Always provide accessible labels
<Button aria-label="Delete project">
  <Trash2 className="h-4 w-4" />
</Button>

// ✅ Use semantic HTML
<Dialog>
  <DialogTrigger asChild>
    <Button>Open Settings</Button>
  </DialogTrigger>
  <DialogContent>
    <DialogHeader>
      <DialogTitle>Settings</DialogTitle>
      <DialogDescription>
        Manage your account settings and preferences.
      </DialogDescription>
    </DialogHeader>
  </DialogContent>
</Dialog>

// ✅ Form labels for inputs
<FormField
  control={form.control}
  name="email"
  render={({ field }) => (
    <FormItem>
      <FormLabel htmlFor="email">Email</FormLabel>
      <FormControl>
        <Input id="email" type="email" {...field} />
      </FormControl>
    </FormItem>
  )}
/>
```

## Dark Mode Support

### Automatic Dark Mode

shadcn/ui components automatically support dark mode through CSS variables:

```typescript
// No changes needed - components adapt automatically
<Card>
  <CardHeader>
    <CardTitle>Auto-adapting Card</CardTitle>
  </CardHeader>
  <CardContent>
    This card automatically adjusts for light/dark mode
  </CardContent>
</Card>
```

### Custom Dark Mode Styling

```typescript
// app/components/ui/card.tsx - Add dark mode specific styles
export function Card({ className, ...props }: React.HTMLAttributes<HTMLDivElement>) {
  return (
    <div
      className={cn(
        "rounded-lg border bg-card text-card-foreground shadow-sm",
        // Custom dark mode styling
        "dark:shadow-xl dark:border-gray-700",
        className
      )}
      {...props}
    />
  );
}
```

## Integration with React Router

### Forms with React Router Actions

```typescript
// app/routes/projects/new.tsx
import { Form } from "react-router";
import type { Route } from "./+types/new";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

export async function action({ request }: Route.ActionArgs) {
  const formData = await request.formData();
  const project = await db.project.create({
    data: {
      name: formData.get("name") as string,
      description: formData.get("description") as string,
    },
  });
  return redirect(`/projects/${project.id}`);
}

export default function NewProject() {
  return (
    <Form method="post" className="space-y-6">
      <div className="grid gap-2">
        <Label htmlFor="name">Project Name</Label>
        <Input id="name" name="name" required />
      </div>
      <div className="grid gap-2">
        <Label htmlFor="description">Description</Label>
        <Input id="description" name="description" />
      </div>
      <Button type="submit">Create Project</Button>
    </Form>
  );
}
```

### Loading States

```typescript
import { useNavigation } from "react-router";
import { Button } from "@/components/ui/button";
import { Loader2 } from "lucide-react";

export default function ProjectForm() {
  const navigation = useNavigation();
  const isSubmitting = navigation.state === "submitting";

  return (
    <Form method="post">
      <Input name="name" required />
      <Button type="submit" disabled={isSubmitting}>
        {isSubmitting && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
        {isSubmitting ? "Creating..." : "Create Project"}
      </Button>
    </Form>
  );
}
```

## Component Composition Patterns

### Reusable Composite Components

```typescript
// app/components/ProjectCard.tsx
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { MoreHorizontal } from "lucide-react";
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";

export function ProjectCard({ project }: { project: Project }) {
  return (
    <Card>
      <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
        <CardTitle className="text-base font-medium">
          {project.name}
        </CardTitle>
        <DropdownMenu>
          <DropdownMenuTrigger asChild>
            <Button variant="ghost" size="icon">
              <MoreHorizontal className="h-4 w-4" />
            </Button>
          </DropdownMenuTrigger>
          <DropdownMenuContent align="end">
            <DropdownMenuItem>Edit</DropdownMenuItem>
            <DropdownMenuItem>Duplicate</DropdownMenuItem>
            <DropdownMenuItem className="text-destructive">
              Delete
            </DropdownMenuItem>
          </DropdownMenuContent>
        </DropdownMenu>
      </CardHeader>
      <CardContent>
        <div className="flex items-center justify-between">
          <Badge variant={project.status === "active" ? "default" : "secondary"}>
            {project.status}
          </Badge>
          <span className="text-sm text-muted-foreground">
            {project.taskCount} tasks
          </span>
        </div>
      </CardContent>
    </Card>
  );
}
```

## Testing shadcn/ui Components

### Component Testing

```typescript
// tests/components/Button.test.tsx
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { Button } from "@/components/ui/button";

describe("Button", () => {
  it("renders with text", () => {
    render(<Button>Click me</Button>);
    expect(screen.getByText("Click me")).toBeInTheDocument();
  });

  it("handles click events", async () => {
    const onClick = vi.fn();
    render(<Button onClick={onClick}>Click me</Button>);

    await userEvent.click(screen.getByText("Click me"));
    expect(onClick).toHaveBeenCalledTimes(1);
  });

  it("applies variant styles", () => {
    render(<Button variant="destructive">Delete</Button>);
    const button = screen.getByText("Delete");
    expect(button).toHaveClass("bg-destructive");
  });
});
```

## References

- shadcn/ui docs: https://ui.shadcn.com/
- shadcn/ui components: https://ui.shadcn.com/docs/components
- Radix UI (primitives): https://www.radix-ui.com/
- TailwindCSS integration: `standards-apes/tech/tech-tailwindcss.md`
- React Hook Form: https://react-hook-form.com/
- Zod validation: https://zod.dev/
