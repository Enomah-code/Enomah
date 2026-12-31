Build MyFolioRow, a mobile-first web app for phones (it must also adapt to tablet and desktop). Do not ask any question. You have about 5 credits for this message: build only the screens under "BUILD NOW", finished and polished, then stop. The rest of this brief is context so that the structure can grow later.

BUILD NOW
1. Welcome screen, with "Explorer la démo" as the creative or as the client. No account and no sign-in yet, no backend yet: use one typed local set of sample data, clearly marked "Démo", shared by all screens, with changes kept during the visit.
2. Creative: dashboard, orders list, order page with its step cycle, services, my studio. All other sections are left out of the menu for now.
3. Client: studio public page, service configurator with live price, simulated payment, order tracking.
What the client orders must appear in the creative's orders, and each step the creative takes must appear on the client's tracking.

The sections below describe the complete product. Where they mention native apps, database, sign-in or other modules, that is for later messages, not this one.


HOW I WANT YOU TO WORK
- Do not ask me any question: everything you need is below. When something is missing, decide yourself and keep going.
- Complete design freedom. I deliberately give you no colours, no theme, no typography, no layout, no reference. Surprise me with your own strongest, most distinctive and most polished art direction, as a world-class product designer would. You choose the navigation pattern too.
- Do not generate images or videos. Do not buy or publish anything. Do not connect a real payment provider.
- Build in the priority order given at the end, so that what exists is finished and works. Every button must do something real: no dead buttons, no "coming soon" screens. If you run short, leave a feature out rather than fake it, and list at the end what is not built.
- Interface in French by default, with a complete English version and a FR/EN switch.
- The data must come from the database. Add one demo studio with realistic sample data, clearly marked "Démo", that anyone can open from the welcome screen without an account ("Explorer la démo"), both as the creative and as the client, so I can judge every screen immediately. Never mix invented figures into a real account.

WHAT IT IS
MyFolioRow is a platform for digital creatives (graphic designers, video editors, motion designers, videographers, photographers, web designers, podcasters, agencies), Africa first, then international. Each creative gets a studio: a public showcase, services sold at a calculated price or on quote, appointments, a protected payment, project follow-up, delivery of files, client messages, marketing and statistics. Think "the turnkey studio for selling creative services". It is studio first: the creative brings their own clients through their link. A marketplace will come later: do not build it and do not mention it.
Vocabulary: always "studio", never "boutique"; "Offres et services"; "créatif" and "client". Only services are sold, no downloadable products.

THE USERS
1. The creative: runs the studio.
2. The client: discovers a studio, configures a service, gets a quote, books, pays, follows the order, approves, asks for changes, downloads. One single client account for all studios. A creative only ever sees their own clients, orders and messages.
Someone can be both, and can switch role inside the app.

DECISIONS ALREADY MADE (respect them)
- Private beta: creatives join by invitation link. Clients register freely.
- Sign-in: 6-digit code by e-mail, no password. For creatives, second step with an authenticator app (TOTP) and 10 single-use backup codes. List of devices and sign-out everywhere.
- Free access, no subscription. The platform earns a commission per order: 15 %, then 10 % for good from the 1st of the month after 4,000,000 FCFA of cumulative released sales. Beta creatives: 0 % during the test period (45 days), then 8 %, then 5 % for life past the same threshold. Rate and total are counted per studio. The creative sees the commission percentage on each order; the client never sees it.
- The platform never holds the creatives' money: a licensed payment provider holds it, releases it and pays it out. In this version use a clearly labelled simulated payment (Mobile Money, card) with success, failure and abandoned cases. The wallet is read-only: available, pending, on hold, history; withdrawals happen at the provider.
- Protected payment: the client pays, the money is held, the creative delivers, the client approves (or automatic approval 7 days after delivery), then the money is released. Until the order is fully paid the client only sees protected previews (watermark with their name and order reference, low resolution, no download); full files unlock after full payment.
- Service fee paid by the client: 4 %. If the creative cancels an order they already accepted, those fees are due by them, shown before confirming.
- Currencies per studio: FCFA (XOF, no decimals, default), euro, US dollar. Default time zone Africa/Porto-Novo.
- At most 4 studios per person, with a studio switcher.
- No SMS and no WhatsApp messages. Notifications: in-app, push and e-mail, quiet hours 22:00 to 07:00.
- AI never creates, publishes, sends or moves money by itself: it only suggests, prepares drafts and reports; the creative validates.
- Revenue is always shown gross. Charts have a comparison with the previous period (up, down, stable, never by colour alone) and a table view.
- Screens contain no explanatory rules or instruction paragraphs. Messages appear only at the moment of an action or an error. Sensitive or irreversible actions ask for confirmation.
- Readable unique references for studios, orders, quotes, clients and appointments.
- Light, dark and automatic appearance. Accessible: contrast, screen readers, large text, comfortable touch targets. Works well on small, inexpensive Android phones and slow connections.

CREATIVE SPACE, sections in this order
1. Tableau de bord: greeting by time of day, what needs action today, key figures by period (day, week, month, year, calendar range), revenue trend, upcoming appointments, setup checklist for a new studio.
2. Suivi des ventes: each day's sales with details, started but unfinished payments with reminder, link to the client.
3. Commandes: to accept, to deliver, awaiting approval, completed, cancelled. Steps: À payer, Reçue, Acceptée, En cours, En retouche, Livrée, Terminée, Annulée, Litige. The creative has 48 h to accept or decline (automatic refund if not accepted) or can turn on automatic acceptance. Order page with Résumé, Livrables, Messages, Historique. Deliver by uploaded files (recommended, protected, with versions V1, V2) or by link (only if fully paid). Included number of revisions. Cancel with reason.
4. Tâches: computed from activity (orders, appointments, quotes, messages), À faire, En attente, Reportée, Faite; done tasks stay struck through until the end of the day.
5. Clients: file with contact, orders, total spent, notes, tags, history.
6. Messages: real-time chat per client and order, attachments, voice notes, read receipts, quick replies, comments pinned on an image or at a moment of a video, warning when contact details are exchanged before payment.
7. Mon studio: identity (name, slogan, logo, cover, bio, trades, social links), portfolio, showcase editor (order and visibility of sections, theme, colours, fonts, button text, with preview then publish), SEO, share link and QR code, and Agenda (day, week, month; several time slots per weekday at any hour, exceptions, holidays, duration, buffer, video call or on site; requests to confirm, decline or move; reminders 24 h, 1 h and 15 min before).
8. Offres et services: title, trade category, description, media, price fixed, calculated live (quantity, options, urgent deadline) or on quote, delivery time, revisions, deliverables, brief questions, FAQ, draft/published/archived, duplicate, reorder. Quotes: create, send, accept, expire.
9. Marketing: campaigns with tracked links, discounts and promo codes with start, end and countdown, struck-through price, announcement banner, proofs (show, hide, feature testimonials), spotlight on a service or a trade, embeddable widget, suggest a tool.
10. Statistiques: revenue, orders, visits, conversion rate, new clients; sources, countries, devices, top services, campaigns.
11. Avis: only after a paid and delivered order, overall and sub-ratings (quality, communication, deadlines, value); no public reply, reply by message, report.
12. Portefeuille: read-only balances, movements, commission per order, link to the provider.
13. Avancé: Trophées (levels Bronze, Argent, Or, Platine, Saphir, Émeraude based on released sales), shareable journey card, PDF statements, exports CSV and Excel, media library, trash with restore.
14. Organisation (only for teams): members, roles administrator, manager, creative, accounting; assign orders.
15. Intégrations, grouped: AI (Claude, ChatGPT, read and drafts only), API keys and webhooks, calendars (Google, Outlook, Apple) with Google Meet link for accepted appointments, ad pixels (Meta, TikTok, Google Analytics), others (Zapier, Make, n8n, Google Drive, Dropbox, YouTube, Vimeo, Telegram, Brevo, Mailchimp). In this version show the catalogue, the detail and the permissions, and an honest "Non connectée" state; never pretend that a connection succeeded.
16. Automatisation: workflows with a trigger (order paid, accepted, delivered, quote unanswered, payment abandoned, appointment, review request, inactive client), conditions, delays, up to 10 steps, ready-made templates, variables, on/off, test, log.
17. Paramètres: profile, appearance, language, time zone, currency, e-mail addresses and sender name, studio address and custom domain, notifications by event and channel, weekly report (Monday 8:00, on) and daily report (off), client reminders (automatic, customised, off), security, privacy, data export, delete account.
Always reachable: global search, Disponible / Indisponible switch (when unavailable, new orders and quotes are paused, already sent quotes remain payable), notifications, create a service, Mon plan (current commission, progress to the next rate, plans), Mes studios, help centre with search, view my studio as a client.
A suspended studio stays readable but cannot sell.

CLIENT SIDE
Studio public page (open by link or QR code): presentation, portfolio, services, testimonials, availability. Service configurator with live price, brief and attachments, promo code. Request a quote, accept it, book an appointment. Simulated checkout with clear total. My orders with step-by-step tracking, protected preview, approve, request a revision with comments, open a dispute, download, invoice and receipt. Messages, appointments, reviews, profile, notifications, language, appearance.

PRIORITY ORDER
1. Welcome, demo access, sign-in, creative onboarding (trade, studio name, first service, availability).
2. Creative: dashboard, orders and order page with the full step cycle, services, messages, my studio and public page.
3. Client: public page, configurator, simulated payment, order tracking, protected preview, approval.
4. Agenda, quotes, clients, tasks, sales tracking, statistics, wallet, reviews.
5. Marketing, automation, integrations, advanced, organisation, settings, plan, second studio.
Protect every table so that a creative or a client can only read their own data, enforce the order steps and the file protection on the server, and check the main journey end to end before you finish.
