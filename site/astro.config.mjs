// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
	site: 'https://justgreg.dev',
	integrations: [
		starlight({
			title: 'justgreg',
			description:
				'A lightweight, multi-harness starter plugin for non-developers and builders who want to vibe-code real tools without drowning in build steps, broken UIs, or messy git habits.',
			favicon: '/favicon.png',
			logo: {
				src: './src/assets/logo.png',
				alt: 'justgreg',
			},
			social: [
				{
					icon: 'github',
					label: 'GitHub',
					href: 'https://github.com/sudocarlos/justgreg',
				},
			],
			customCss: ['./src/styles/custom.css'],
			components: {
				ThemeSelect: './src/components/ThemeToggle.astro',
			},
			sidebar: [
				{
					label: 'Getting Started',
					items: [
						{ label: 'Install & Setup', slug: 'getting-started/install' },
						{ label: 'First 3 Prompts', slug: 'getting-started/first-prompts' },
						{ label: 'Safety Rules & Ponytail', slug: 'getting-started/safety-rules' },
					],
				},
				{
					label: 'Skills (14)',
					items: [
						{ label: 'Prototyping, Design & QA', slug: 'skills/prototyping-and-design' },
						{ label: 'Research, Planning & Building', slug: 'skills/planning-and-building' },
						{ label: 'Shipping & Hygiene', slug: 'skills/shipping-and-hygiene' },
					],
				},
				{
					label: 'Reference',
					items: [{ label: 'Supported Harnesses', slug: 'reference/harnesses' }],
				},
			],
		}),
	],
});
