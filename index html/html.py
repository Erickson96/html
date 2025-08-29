!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Accessible, SEO‑Friendly HTML5 Starter Page</title>
  <meta name="description" content="A simple HTML5 page demonstrating semantic structure, accessibility landmarks, and basic on‑page SEO best practices." />
  <meta name="author" content="Erickson Matheka" />
  <meta name="robots" content="index, follow" />
  <link rel="canonical" href="https://example.com/" />

  <!-- Open Graph (helps with sharing previews) -->
  <meta property="og:title" content="Accessible, SEO‑Friendly HTML5 Starter Page" />
  <meta property="og:description" content="Semantic HTML with accessibility landmarks and beginner SEO." />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://example.com/" />
  <meta property="og:image" content="https://via.placeholder.com/1200x630.png?text=Accessible+SEO+Starter" />

  <!-- Structured data (basic Website schema) -->
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": "Accessible, SEO‑Friendly HTML5 Starter Page",
    "url": "https://example.com/",
    "description": "A simple HTML5 page demonstrating semantic structure, accessibility landmarks, and basic on‑page SEO best practices.",
    "inLanguage": "en",
    "author": {
      "@type": "Person",
      "name": "Erickson Matheka",
      "email": "ericksonmatheka3@gmail.com"
    }
  }
  </script>

  <!-- No CSS or JS required for this assignment. Skip link will still work without styles. -->
</head>
<body>
  <!-- Skip link for keyboard users -->
  <a href="#main-content">Skip to main content</a>

  <!-- Site Header (landmark) -->
  <header>
    <h1>Accessible & SEO‑Friendly HTML5 Demo</h1>

    <!-- Primary Navigation (landmark) -->
    <nav aria-label="Primary">
      <ul>
        <li><a href="#about" aria-current="page">About</a></li>
        <li><a href="#features">Features</a></li>
        <li><a href="#faq">FAQ</a></li>
        <li><a href="#contact">Contact</a></li>
      </ul>
    </nav>

    <!-- Breadcrumbs improve orientation for users and crawlers -->
    <nav aria-label="Breadcrumb">
      <ol>
        <li><a href="#">Home</a></li>
        <li aria-current="page">HTML5 Demo</li>
      </ol>
    </nav>
  </header>

  <!-- Main Content (landmark) -->
  <main id="main-content">
    <!-- Article represents a standalone piece of content -->
    <article>
      <header>
        <h2 id="about">What This Page Demonstrates</h2>
        <p>
          This page showcases <strong>semantic HTML5 structure</strong>,
          <strong>accessibility landmarks</strong>, and <strong>basic SEO</strong>.
          It avoids generic wrappers like <code>&lt;div&gt;</code> and 
          <code>&lt;span&gt;</code> unless necessary.
        </p>
        <p>
          <time datetime="2025-08-29">Updated on August 29, 2025</time>
        </p>
      </header>

      <section aria-labelledby="features-heading">
        <h3 id="features-heading">Key Features</h3>
        <ul>
          <li>Clear landmarks: <code>&lt;header&gt;</code>, <code>&lt;nav&gt;</code>, <code>&lt;main&gt;</code>, <code>&lt;article&gt;</code>, <code>&lt;section&gt;</code>, <code>&lt;aside&gt;</code>, <code>&lt;footer&gt;</code>.</li>
          <li>Logical heading hierarchy: one <code>&lt;h1&gt;</code> per page, then <code>&lt;h2&gt;</code> and <code>&lt;h3&gt;</code> for subsections.</li>
          <li>Accessible navigation with labels and a skip link for keyboard users.</li>
          <li>Descriptive alternative text for images.</li>
          <li>SEO basics: meaningful titles, meta description, canonical URL, Open Graph, and structured data.</li>
        </ul>

        <figure>
          <img src="https://via.placeholder.com/800x400.png?text=Semantic+HTML5" alt="Diagram illustrating semantic HTML5 landmarks such as header, nav, main, article, and footer." />
          <figcaption>Semantic structure helps both users and search engines understand your content.</figcaption>
        </figure>
      </section>

      <section aria-labelledby="content-structure-heading">
        <h3 id="content-structure-heading">Content Structure Example</h3>
        <p>
          Below is an example of how you might structure content for a small product or project description while staying human‑readable and crawler‑friendly.
        </p>
        <section aria-labelledby="benefits-heading">
          <h4 id="benefits-heading">Benefits</h4>
          <ul>
            <li>Easy to navigate with a keyboard and screen readers.</li>
            <li>Clear topic signals for search engines via headings and landmarks.</li>
            <li>Shareable previews thanks to Open Graph metadata.</li>
          </ul>
        </section>
        <section aria-labelledby="use-cases-heading">
          <h4 id="use-cases-heading">Use Cases</h4>
          <ol>
            <li>Landing pages for simple projects.</li>
            <li>Documentation and how‑to guides.</li>
            <li>Portfolio entries that highlight accessibility.</li>
          </ol>
        </section>
      </section>

      <section aria-labelledby="faq">
        <h3 id="faq">Frequently Asked Questions</h3>
        <details>
          <summary>Why avoid unnecessary <code>div</code>s and <code>span</code>s?</summary>
          <p>Semantic tags communicate meaning and structure to assistive tech and search engines, improving usability and SEO.</p>
        </details>
        <details>
          <summary>Do I need CSS for accessibility?</summary>
          <p>No. Good semantics work without CSS. Styling can enhance focus indicators and the visibility of skip links, but structure comes first.</p>
        </details>
      </section>

      <!-- Complementary info that’s related but not essential to the main narrative -->
      <aside aria-labelledby="pro-tips-heading">
        <h3 id="pro-tips-heading">Pro Tips</h3>
        <ul>
          <li>Use descriptive link text (e.g., “View features” not “Click here”).</li>
          <li>Provide alt text that conveys the image’s purpose, not its pixels.</li>
          <li>Keep one clear <code>&lt;h1&gt;</code> and nest headings in order (no skipping levels).</li>
        </ul>
      </aside>

      <footer>
        <p id="contact"><strong>Contact:</strong> <a href="mailto:ericksonmatheka3@gmail.com">ericksonmatheka3@gmail.com</a></p>
        <address>
          Example Company · 123 Web Way · Nairobi, KE
        </address>
      </footer>
    </article>
  </main>

  <!-- Site Footer (landmark) -->
  <footer>
    <p>© <span id="year">2025</span> Erickson Matheka. All rights reserved.</p>
  </footer>
</body>
</html>
