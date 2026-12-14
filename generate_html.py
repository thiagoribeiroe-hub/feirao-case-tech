import base64
import os

with open('public/assets/aistudio/LOGO_GRUPO_FEIR_O__2__a1a1481c.png', 'rb') as f:
    b64_logo = base64.b64encode(f.read()).decode('utf-8')
logo_src = f"data:image/png;base64,{b64_logo}"

html_content = f"""<!doctype html>
<html lang="pt-BR" class="scroll-smooth">
  <head>
    <!-- Google Tag Manager -->
    <script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
    new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
    j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
    'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
    }})(window,document,'script','dataLayer','GTM-PPH7W5K7');</script>
    <!-- End Google Tag Manager -->

    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Feirão de Celulares CASE TECH | 18, 19 e 20 de Dezembro</title>
    <meta name="description" content="Entre no Grupo VIP do Feirão CASE TECH e receba ofertas e informações primeiro. Samsung e Motorola a partir de R$299 e iPhone a partir de R$499. Consulte modelos disponíveis na loja." />
    <meta property="og:title" content="Feirão de Celulares CASE TECH | 18, 19 e 20 de Dezembro" />
    <meta property="og:description" content="Entre no Grupo VIP do Feirão CASE TECH e receba ofertas e informações primeiro. Samsung e Motorola a partir de R$299 e iPhone a partir de R$499. Consulte modelos disponíveis na loja." />
    <meta property="og:type" content="website" />
    <meta name="theme-color" content="#0a0a0a" />

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cabinet+Grotesk:wght@700;800;900&family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
      tailwind.config = {{
        theme: {{
          extend: {{
            fontFamily: {{
              sans: ['"Plus Jakarta Sans"', 'sans-serif'],
              display: ['"Cabinet Grotesk"', 'sans-serif'],
            }},
            colors: {{
              brand: {{
                yellow: '#FFE500',
                yellowHover: '#E6CE00',
                dark: '#0A0A0A',
                surface: '#121212',
                card: '#181818',
                border: '#262626'
              }}
            }}
          }}
        }}
      }}
    </script>
    <style>
      body {{
        background-color: #0A0A0A;
        color: #FFFFFF;
        font-family: 'Plus Jakarta Sans', sans-serif;
      }}
      .font-display {{
        font-family: 'Cabinet Grotesk', sans-serif;
      }}
      .bg-radial-glow {{
        background: radial-gradient(circle at 50% 15%, rgba(255, 229, 0, 0.12) 0%, rgba(10, 10, 10, 0) 70%);
      }}
      .bg-grid-pattern {{
        background-size: 28px 28px;
        background-image: 
          linear-gradient(to right, rgba(255, 255, 255, 0.025) 1px, transparent 1px),
          linear-gradient(to bottom, rgba(255, 255, 255, 0.025) 1px, transparent 1px);
      }}
      @keyframes floatSlow {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-8px); }}
      }}
      .animate-float-slow {{
        animation: floatSlow 4s ease-in-out infinite;
      }}
      @keyframes ctaPulse {{
        0%, 100% {{ box-shadow: 0 0 25px rgba(255, 229, 0, 0.35); }}
        50% {{ box-shadow: 0 0 45px rgba(255, 229, 0, 0.6); }}
      }}
      .btn-cta-glow {{
        animation: ctaPulse 3s infinite ease-in-out;
      }}
    </style>

    <!-- Meta Pixel Code -->
    <script>
    !function(f,b,e,v,n,t,s)
    {{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?
    n.callMethod.apply(n,arguments):n.queue.push(arguments)}};
    if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
    n.queue=[];t=b.createElement(e);t.async=!0;
    t.src=v;s=b.getElementsByTagName(e)[0];
    s.parentNode.insertBefore(t,s)}}(window, document,'script',
    'https://connect.facebook.net/en_US/fbevents.js');
    fbq('init', '1996720144376333');
    fbq('track', 'PageView');
    </script>
    <!-- End Meta Pixel Code -->
  </head>
  <body class="bg-[#0A0A0A] text-white selection:bg-[#FFE500] selection:text-black relative pb-24 md:pb-0 overflow-x-hidden">
    <!-- Google Tag Manager (noscript) -->
    <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-PPH7W5K7"
    height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
    <!-- End Google Tag Manager (noscript) -->
    <!-- Meta Pixel Code (noscript) -->
    <noscript><img height="1" width="1" style="display:none"
    src="https://www.facebook.com/tr?id=1996720144376333&ev=PageView&noscript=1"
    /></noscript>
    <!-- End Meta Pixel Code (noscript) -->

    <!-- Top Bar -->
    <header class="sticky top-0 z-50 w-full bg-[#0A0A0A]/95 backdrop-blur-md border-b border-[#1F1F1F]">
      <div class="max-w-6xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
        
        <!-- Logo do Feirão -->
        <div class="flex items-center gap-2.5">
          <img 
            src="{logo_src}" 
            alt="Logo Feirão Case Tech" 
            class="h-11 sm:h-12 w-auto object-contain"
          />
          <div class="flex flex-col text-left">
            <span class="font-display font-black tracking-tight text-xs sm:text-sm uppercase text-white leading-tight">
              CASE <span class="text-[#FFE500]">TECH</span>
            </span>
            <span class="text-[9px] sm:text-[10px] text-[#FFE500] font-black uppercase tracking-wider">
              18, 19 E 20 DE DEZEMBRO
            </span>
          </div>
        </div>

        <!-- Data do Feirão -->
        <div class="hidden md:flex items-center gap-2 text-xs font-black uppercase tracking-wider text-neutral-300">
          <span class="w-2 h-2 rounded-full bg-[#FFE500] animate-ping"></span>
          <span class="text-[#FFE500]">18, 19 E 20 DE DEZEMBRO</span>
          <span class="text-neutral-600">·</span>
          <span class="text-neutral-400">LOJA OFICIAL EM SBC</span>
        </div>

        <!-- Direct CTA -->
        <div class="flex items-center gap-2">
          <a
            href="https://chat.whatsapp.com/BjGU7YarD8U8N1M6V9FnYG"
            target="_blank"
            rel="noopener noreferrer"
            class="inline-flex items-center gap-2 px-5 py-2 text-xs sm:text-sm font-black text-black bg-[#FFE500] hover:bg-[#E6CE00] transition-transform uppercase tracking-wider font-display rounded-full active:scale-95 shadow-[0_0_20px_rgba(255,229,0,0.35)]"
          >
            <span>🔥 GRUPO VIP</span>
          </a>
        </div>

      </div>
    </header>

    <main>
      <!-- BLOCO 1 — HERO / CONVERSÃO PRINCIPAL -->
      <section class="relative overflow-hidden pt-8 pb-14 md:py-16 lg:py-20 border-b border-[#1E1E1E] bg-radial-glow">
        <div class="absolute inset-0 bg-grid-pattern opacity-30 pointer-events-none"></div>
        <div class="absolute top-12 left-1/2 -translate-x-1/2 w-[600px] h-[350px] bg-[#FFE500]/10 rounded-full blur-[140px] pointer-events-none"></div>

        <div class="max-w-6xl mx-auto px-4 sm:px-6 relative z-10 text-center">
          
          <!-- Badges de Confirmação -->
          <div class="flex flex-wrap items-center justify-center gap-2.5 mb-5">
            <div class="inline-flex items-center justify-center bg-[#FFE500] text-black px-4 py-1.5 rounded-full border-2 border-black shadow-sm font-display font-black tracking-widest text-xs sm:text-sm uppercase">
              CASE TECH
            </div>
            <div class="inline-flex items-center gap-1.5 bg-[#141414] border border-[#FFE500]/40 text-[#FFE500] px-3.5 py-1 rounded-full text-xs font-black uppercase tracking-wider shadow-sm">
              <span>📅 18, 19 E 20 DE DEZEMBRO</span>
            </div>
            <div class="inline-flex items-center gap-1.5 bg-[#141414] border border-[#2B2B2B] text-neutral-300 px-3.5 py-1 rounded-full text-xs font-black uppercase tracking-wider shadow-sm">
              <span>📍 LOJA OFICIAL EM SÃO BERNARDO DO CAMPO</span>
            </div>
          </div>

          <!-- Logo Sutil do Feirão -->
          <div class="flex justify-center mb-3">
            <img 
              src="{logo_src}" 
              alt="Logo Oficial Feirão de Celulares Case Tech"
              class="w-36 sm:w-44 md:w-48 h-auto object-contain filter drop-shadow-md animate-float-slow"
            />
          </div>

          <!-- Headline Principal -->
          <h1 class="font-display font-black text-5xl sm:text-6xl md:text-7xl lg:text-8xl tracking-tight uppercase leading-[0.9] text-white mb-3 max-w-4xl mx-auto">
            FEIRÃO DE CELULARES
            <span class="block text-[#FFE500]">CASE TECH</span>
          </h1>

          <!-- Linha de Impacto -->
          <p class="font-display font-black text-lg sm:text-xl md:text-2xl text-neutral-100 uppercase tracking-tight mb-8">
            OFERTAS ESPECIAIS <span class="text-[#FFE500]">ATÉ DURAREM OS ESTOQUES.</span>
          </p>

          <!-- 3 Grandes Destaques de Preço -->
          <div class="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8 text-left">
            
            <!-- DESTAQUE 1: CAPINHA A 1 REAL (1 POR CPF) -->
            <div class="relative bg-[#FFE500] text-black p-5 sm:p-6 rounded-2xl border-4 border-black shadow-[0_10px_30px_rgba(255,229,0,0.3)] flex flex-col justify-between overflow-hidden transform md:-translate-y-1 hover:scale-[1.02] transition-transform">
              <div class="absolute top-0 right-0 bg-black text-[#FFE500] text-[10px] font-black uppercase px-3 py-1 rounded-bl-xl tracking-wider">
                SUPER DESTAQUE
              </div>
              <div>
                <span class="inline-block bg-black text-[#FFE500] text-[10px] font-black uppercase px-2.5 py-0.5 rounded-full mb-2">
                  OFERTA ESPECIAL DO FEIRÃO
                </span>
                <h3 class="font-display font-black text-3xl sm:text-4xl uppercase leading-none tracking-tight text-black mb-1">
                  CAPINHA POR R$ 1
                </h3>
              </div>
              <div class="mt-4 pt-3 border-t-2 border-black/20 space-y-1">
                <p class="font-black text-sm uppercase tracking-tight text-black flex items-center gap-1.5">
                  <span class="w-2 h-2 rounded-full bg-black shrink-0"></span>
                  1 UNIDADE POR CPF.
                </p>
                <p class="font-bold text-xs uppercase tracking-wide text-black/80 flex items-center gap-1.5">
                  <span class="w-2 h-2 rounded-full bg-black shrink-0"></span>
                  ATÉ DURAREM OS ESTOQUES.
                </p>
              </div>
            </div>

            <!-- DESTAQUE 2: SAMSUNG E MOTOROLA -->
            <div class="relative bg-[#121212] border-2 border-[#2B2B2B] hover:border-[#FFE500]/60 transition-colors p-5 sm:p-6 rounded-2xl flex flex-col justify-between">
              <div class="absolute top-0 right-0 bg-[#222222] text-neutral-300 text-[10px] font-black uppercase px-3 py-1 rounded-tr-xl rounded-bl-xl tracking-wider">
                ANDROID SELECIONADOS
              </div>
              <div>
                <span class="block text-xs font-black text-neutral-400 uppercase tracking-wider mb-1">
                  SAMSUNG E MOTOROLA
                </span>
                <span class="block text-[11px] font-bold text-neutral-500 uppercase tracking-wider">
                  A PARTIR DE
                </span>
                <div class="mt-1 flex items-baseline gap-1.5">
                  <span class="text-base font-bold text-[#FFE500]">R$</span>
                  <span class="font-display text-4xl sm:text-5xl font-black text-[#FFE500] tracking-tight leading-none">
                    299
                  </span>
                </div>
              </div>
              <div class="mt-4 pt-3 border-t border-[#222222] flex items-center justify-between text-xs text-neutral-400">
                <span>Vários modelos</span>
                <span class="text-[#FFE500] font-bold">100% Originais</span>
              </div>
            </div>

            <!-- DESTAQUE 3: IPHONE -->
            <div class="relative bg-[#121212] border-2 border-[#FFE500] p-5 sm:p-6 rounded-2xl flex flex-col justify-between shadow-[0_0_25px_rgba(255,229,0,0.15)]">
              <div class="absolute top-0 right-0 bg-[#FFE500] text-black text-[10px] font-black uppercase px-3 py-1 rounded-tr-xl rounded-bl-xl tracking-wider">
                DESTAQUE IPHONE
              </div>
              <div>
                <span class="block text-xs font-black text-white uppercase tracking-wider mb-1 flex items-center gap-1.5">
                  IPHONE <span class="text-[#FFE500]">★</span>
                </span>
                <span class="block text-[11px] font-bold text-neutral-400 uppercase tracking-wider">
                  A PARTIR DE
                </span>
                <div class="mt-1 flex items-baseline gap-1.5">
                  <span class="text-base font-bold text-[#FFE500]">R$</span>
                  <span class="font-display text-4xl sm:text-5xl font-black text-[#FFE500] tracking-tight leading-none">
                    499
                  </span>
                </div>
              </div>
              <div class="mt-4 pt-3 border-t border-[#222222] flex items-center justify-between text-xs text-neutral-400">
                <span>Linha Apple</span>
                <span class="text-[#FFE500] font-bold">Condição Única</span>
              </div>
            </div>

          </div>

          <!-- Disclaimers Legais -->
          <div class="flex flex-wrap items-center justify-center gap-x-6 gap-y-1 text-xs text-neutral-400 font-medium mb-8">
            <span>*Consulte modelos disponíveis na loja.</span>
            <span>*Ofertas válidas enquanto durarem os estoques.</span>
            <span>*Imagens meramente ilustrativas.</span>
          </div>

          <!-- Marcas que Serão Vendidas -->
          <div class="bg-[#141414] border border-[#262626] rounded-2xl p-5 mb-8 max-w-4xl mx-auto shadow-md">
            <div class="flex items-center justify-center gap-2 text-xs font-black uppercase tracking-widest text-[#FFE500] mb-3">
              <span>📱 MARCAS QUE SERÃO VENDIDAS NO FEIRÃO</span>
            </div>
            
            <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-6 gap-2.5">
              <div class="bg-[#1A1A1A] border border-[#2E2E2E] p-3 rounded-xl flex flex-col items-center justify-center text-center">
                <span class="font-display font-black text-sm sm:text-base text-white uppercase tracking-tight">IPHONE</span>
                <span class="text-[10px] text-neutral-400 font-medium uppercase mt-0.5">Apple</span>
              </div>
              <div class="bg-[#1A1A1A] border border-[#2E2E2E] p-3 rounded-xl flex flex-col items-center justify-center text-center">
                <span class="font-display font-black text-sm sm:text-base text-white uppercase tracking-tight">SAMSUNG</span>
                <span class="text-[10px] text-neutral-400 font-medium uppercase mt-0.5">Galaxy</span>
              </div>
              <div class="bg-[#1A1A1A] border border-[#2E2E2E] p-3 rounded-xl flex flex-col items-center justify-center text-center">
                <span class="font-display font-black text-sm sm:text-base text-white uppercase tracking-tight">MOTOROLA</span>
                <span class="text-[10px] text-neutral-400 font-medium uppercase mt-0.5">Moto</span>
              </div>
              <div class="bg-[#1A1A1A] border border-[#2E2E2E] p-3 rounded-xl flex flex-col items-center justify-center text-center">
                <span class="font-display font-black text-sm sm:text-base text-white uppercase tracking-tight">XIAOMI</span>
                <span class="text-[10px] text-neutral-400 font-medium uppercase mt-0.5">Global</span>
              </div>
              <div class="bg-[#1A1A1A] border border-[#2E2E2E] p-3 rounded-xl flex flex-col items-center justify-center text-center">
                <span class="font-display font-black text-sm sm:text-base text-white uppercase tracking-tight">REDMI</span>
                <span class="text-[10px] text-neutral-400 font-medium uppercase mt-0.5">Note & Pro</span>
              </div>
              <div class="bg-[#1A1A1A] border border-[#2E2E2E] p-3 rounded-xl flex flex-col items-center justify-center text-center">
                <span class="font-display font-black text-sm sm:text-base text-white uppercase tracking-tight">POCO</span>
                <span class="text-[10px] text-neutral-400 font-medium uppercase mt-0.5">X & F Series</span>
              </div>
            </div>

            <div class="mt-3.5 pt-3 border-t border-[#222222] flex flex-wrap items-center justify-center gap-4 text-[11px] text-neutral-400">
              <span class="font-bold text-neutral-300">✓ 100% Aparelhos Originais</span>
              <span>·</span>
              <span class="font-bold text-neutral-300">✓ Parcelamento em até 21x</span>
              <span>·</span>
              <span class="font-bold text-[#FFE500]">⚡ Venda no Boleto e na Conta de Luz</span>
              <span>·</span>
              <span class="font-bold text-neutral-300">✓ Seu usado como entrada</span>
            </div>
          </div>

          <!-- ÁREA CENTRAL DO GRUPO VIP -->
          <div class="bg-gradient-to-b from-[#181818] via-[#141414] to-[#101010] border-2 border-[#FFE500] rounded-3xl p-6 sm:p-10 max-w-3xl mx-auto shadow-[0_0_50px_rgba(255,229,0,0.22)] relative overflow-hidden">
            <div class="absolute top-0 left-1/2 -translate-x-1/2 w-48 h-1.5 bg-[#FFE500]"></div>

            <div class="inline-flex items-center gap-2 bg-[#FFE500]/15 text-[#FFE500] px-3.5 py-1 rounded-full text-xs font-black uppercase tracking-wider mb-3">
              <span>✨ ACESSO ANTECIPADO EXCLUSIVO</span>
            </div>

            <h2 class="font-display font-black text-2xl sm:text-3xl md:text-4xl uppercase tracking-tight text-white mb-2 leading-tight">
              QUER RECEBER AS OFERTAS ANTES DE TODO MUNDO?
            </h2>

            <p class="text-sm sm:text-base text-neutral-300 max-w-xl mx-auto mb-7 font-normal">
              Entre agora no Grupo VIP do Feirão CASE TECH e receba ofertas, avisos e informações em primeira mão antes da abertura oficial.
            </p>

            <div class="max-w-md mx-auto space-y-3">
              <a
                href="https://chat.whatsapp.com/BjGU7YarD8U8N1M6V9FnYG"
                target="_blank"
                rel="noopener noreferrer"
                class="w-full py-4 sm:py-5 px-6 sm:px-8 bg-[#FFE500] hover:bg-[#E6CE00] text-black font-display font-black text-base sm:text-xl uppercase tracking-wider rounded-full flex items-center justify-center gap-3 transition-transform duration-150 active:scale-95 shadow-[0_6px_35px_rgba(255,229,0,0.5)] btn-cta-glow text-center"
              >
                <span>🔥 ENTRAR NO GRUPO VIP</span>
                <span class="w-7 h-7 rounded-full bg-black text-[#FFE500] flex items-center justify-center shrink-0">→</span>
              </a>

              <a
                href="#lojas"
                class="block w-full py-3 px-4 bg-[#202020] hover:bg-[#2A2A2A] text-neutral-300 hover:text-white font-display font-bold text-xs uppercase tracking-wider rounded-full transition-colors border border-[#333333] text-center"
              >
                <span>📍 VER O ENDEREÇO DA LOJA EM SBC</span>
              </a>
            </div>

            <div class="mt-5 pt-4 border-t border-[#262626] flex flex-wrap items-center justify-center gap-x-4 gap-y-1 text-xs text-neutral-400">
              <span class="font-bold text-[#FFE500] uppercase tracking-wider">✓ ENTRADA GRATUITA</span>
              <span>·</span>
              <span>O grupo não garante reserva de aparelhos</span>
              <span>·</span>
              <span>Atendimento 100% presencial</span>
            </div>

          </div>

        </div>
      </section>

      <!-- BLOCO 2 — REGRAS + LOJAS + ÚLTIMO CTA -->
      <section class="relative py-14 md:py-20 bg-[#0A0A0A] overflow-hidden">
        <div class="max-w-6xl mx-auto px-4 sm:px-6 relative z-10">
          
          <div class="text-center max-w-3xl mx-auto mb-12">
            <div class="inline-flex items-center gap-2 text-xs font-black uppercase tracking-widest text-[#FFE500] mb-2">
              <span>⚡ INFORMAÇÕES CRUCIAIS DO FEIRÃO</span>
            </div>
            <h2 class="font-display font-black text-3xl sm:text-4xl md:text-5xl uppercase tracking-tight text-white mb-2 leading-tight">
              VOCÊ VAI QUERER CHEGAR CEDO.
            </h2>
            <p class="text-base sm:text-lg text-neutral-300 font-medium">
              O Feirão terá condições especiais e ofertas limitadas.
            </p>
          </div>

          <!-- REGRAS -->
          <div class="bg-[#121212] border-2 border-[#262626] rounded-3xl p-6 sm:p-8 md:p-10 mb-16 shadow-xl">
            <div class="flex items-center justify-between pb-5 border-b border-[#262626] mb-6">
              <div class="flex items-center gap-2.5">
                <span class="text-[#FFE500] font-black text-2xl">⚡</span>
                <h3 class="font-display font-black text-xl sm:text-2xl uppercase tracking-tight text-white">
                  ATENÇÃO ÀS REGRAS
                </h3>
              </div>
              <span class="text-xs font-bold text-[#FFE500] uppercase tracking-wider hidden sm:inline-block">
                Dias 18, 19 e 20 de Dezembro
              </span>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 text-xs sm:text-sm">
              <div class="flex items-start gap-3 p-4 bg-[#181818] rounded-2xl border border-[#282828]">
                <span class="text-xl">🕙</span>
                <div>
                  <strong class="block font-black text-white uppercase text-xs sm:text-sm">ABERTURA ÀS 10H</strong>
                  <span class="text-neutral-400 text-xs">Pontual na loja</span>
                </div>
              </div>

              <div class="flex items-start gap-3 p-4 bg-[#181818] rounded-2xl border border-[#282828]">
                <span class="text-xl">👥</span>
                <div>
                  <strong class="block font-black text-white uppercase text-xs sm:text-sm">ATENDIMENTO 100% PRESENCIAL</strong>
                  <span class="text-neutral-400 text-xs">Somente na loja física</span>
                </div>
              </div>

              <div class="flex items-start gap-3 p-4 bg-[#181818] rounded-2xl border border-[#282828]">
                <span class="text-xl">🚶</span>
                <div>
                  <strong class="block font-black text-white uppercase text-xs sm:text-sm">ORDEM DE CHEGADA</strong>
                  <span class="text-neutral-400 text-xs">Atendimento sequencial</span>
                </div>
              </div>

              <div class="flex items-start gap-3 p-4 bg-[#181818] rounded-2xl border border-[#282828]">
                <span class="text-xl">🚫</span>
                <div>
                  <strong class="block font-black text-white uppercase text-xs sm:text-sm">NÃO HAVERÁ RESERVA</strong>
                  <span class="text-neutral-400 text-xs">Sem pré-reserva de aparelhos</span>
                </div>
              </div>

              <div class="flex items-start gap-3 p-4 bg-[#181818] rounded-2xl border border-[#282828]">
                <span class="text-xl">💰</span>
                <div>
                  <strong class="block font-black text-white uppercase text-xs sm:text-sm">DESCONTO À VISTA</strong>
                  <span class="text-neutral-400 text-xs">Maior desconto no pagamento à vista</span>
                </div>
              </div>

              <div class="flex items-start gap-3 p-4 bg-[#181818] rounded-2xl border border-[#282828]">
                <span class="text-xl">💳</span>
                <div>
                  <strong class="block font-black text-white uppercase text-xs sm:text-sm">ATÉ 21X NO CARTÃO</strong>
                  <span class="text-neutral-400 text-xs">Sem juros, quando aplicável</span>
                </div>
              </div>

              <div class="flex items-start gap-3 p-4 bg-[#181818] rounded-2xl border border-[#282828]">
                <span class="text-xl">📱</span>
                <div>
                  <strong class="block font-black text-white uppercase text-xs sm:text-sm">SEU APARELHO NA TROCA</strong>
                  <span class="text-neutral-400 text-xs">Como parte do pagamento</span>
                </div>
              </div>

              <div class="flex items-start gap-3 p-4 bg-[#181818] rounded-2xl border-2 border-[#FFE500]/50 shadow-[0_0_15px_rgba(255,229,0,0.1)]">
                <span class="text-xl">📄</span>
                <div>
                  <strong class="block font-black text-white uppercase text-xs sm:text-sm">NO BOLETO E NA CONTA DE LUZ</strong>
                  <span class="text-[#FFE500] text-xs font-semibold">Venda liberada no Feirão</span>
                </div>
              </div>
            </div>

            <div class="mt-5 p-4 bg-[#FFE500]/10 border border-[#FFE500]/40 rounded-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
              <div class="flex items-center gap-2.5">
                <span class="text-2xl">⏰</span>
                <div>
                  <span class="font-display font-black text-base uppercase text-[#FFE500] tracking-wide block">CHEGUE CEDO</span>
                  <span class="text-xs text-neutral-300">As melhores ofertas e modelos mais concorridos acabam nas primeiras horas.</span>
                </div>
              </div>
              <a
                href="https://chat.whatsapp.com/BjGU7YarD8U8N1M6V9FnYG"
                target="_blank"
                rel="noopener noreferrer"
                class="px-5 py-2.5 bg-[#FFE500] hover:bg-[#E6CE00] text-black font-display font-black text-xs uppercase tracking-wider rounded-full shrink-0 text-center"
              >
                ENTRAR NO GRUPO VIP
              </a>
            </div>
          </div>

          <!-- LOJA OFICIAL -->
          <div id="lojas" class="mb-16 scroll-mt-24">
            <div class="text-center max-w-2xl mx-auto mb-8">
              <div class="inline-flex items-center gap-2 text-xs font-black uppercase tracking-widest text-[#FFE500] mb-2">
                <span class="w-2 h-2 rounded-full bg-[#FFE500] animate-ping"></span>
                <span>ONDE VAI ACONTECER O FEIRÃO</span>
              </div>
              <h3 class="font-display font-black text-2xl sm:text-3xl md:text-4xl uppercase tracking-tight text-white mb-2">
                LOJA OFICIAL EM SÃO BERNARDO DO CAMPO
              </h3>
              <p class="text-sm sm:text-base text-neutral-400 font-medium">
                Atendimento 100% presencial por ordem de chegada nos dias 18, 19 e 20 de Dezembro.
              </p>
            </div>

            <div class="max-w-xl mx-auto">
              <!-- Loja Oficial -->
              <div class="bg-[#121212] border-2 border-[#262626] hover:border-[#FFE500] transition-all p-6 sm:p-8 rounded-3xl relative flex flex-col justify-between shadow-lg">
                <div class="absolute top-0 right-0 bg-[#FFE500] text-black text-[10px] font-black uppercase px-3 py-1 rounded-tr-2xl rounded-bl-xl tracking-wider">
                  LOJA OFICIAL
                </div>
                <div>
                  <div class="flex items-center gap-2 text-xs font-black uppercase text-[#FFE500] mb-2 tracking-wider">
                    <span>📍 JARDIM DO IMPERADOR</span>
                  </div>
                  <h4 class="font-display font-black text-lg sm:text-xl text-white uppercase tracking-tight mb-2">
                    Av. Humberto de Alencar Castelo Branco, 3100
                  </h4>
                  <p class="text-xs text-neutral-400 mb-1 leading-relaxed">
                    Jardim do Imperador, São Bernardo do Campo - SP
                  </p>
                  <p class="text-xs font-mono text-neutral-500 mb-5">
                    CEP: 09851-000
                  </p>
                </div>
                <div class="space-y-3 pt-3 border-t border-[#202020]">
                  <div class="flex items-center justify-between text-[11px] text-neutral-400">
                    <span class="font-bold text-neutral-300">Dias 18, 19 e 20/12</span>
                    <span class="text-[#FFE500] font-bold">Abertura às 10h</span>
                  </div>
                  <a
                    href="https://www.google.com/maps/search/?api=1&query=Av.+Humberto+de+Alencar+Castelo+Branco,+3100+-+Jardim+do+Imperador,+São+Bernardo+do+Campo+-+SP,+09851-000"
                    target="_blank"
                    rel="noopener noreferrer"
                    class="w-full py-3 px-4 bg-[#1C1C1C] hover:bg-[#FFE500] text-neutral-200 hover:text-black font-display font-black text-xs uppercase tracking-wider flex items-center justify-center gap-2 rounded-full transition-colors border border-[#333333]"
                  >
                    <span>ABRIR ROTA NO MAPS →</span>
                  </a>
                </div>
              </div>
            </div>

            <div class="mt-5 max-w-xl mx-auto bg-[#141414] border border-[#262626] rounded-2xl p-4 text-center">
              <p class="text-xs text-neutral-300 font-medium">
                <span class="text-[#FFE500] font-black uppercase mr-1">Dica VIP:</span> 
                Avisos de fluxo, chegada de modelos e informações de estoque da loja serão compartilhados primeiro no grupo VIP do WhatsApp.
              </p>
            </div>
          </div>

          <!-- CTA FINAL -->
          <div class="bg-gradient-to-b from-[#181818] to-[#101010] border-2 border-[#FFE500] rounded-3xl p-6 sm:p-10 md:p-12 text-center max-w-4xl mx-auto relative overflow-hidden shadow-[0_0_50px_rgba(255,229,0,0.2)]">
            <div class="absolute top-0 left-1/2 -translate-x-1/2 w-48 h-1.5 bg-[#FFE500]"></div>

            <h3 class="font-display font-black text-2xl sm:text-3xl md:text-4xl uppercase tracking-tight text-white mb-2 leading-tight">
              NÃO ESPERE O FEIRÃO COMEÇAR PARA DESCOBRIR AS OFERTAS.
            </h3>

            <div class="my-3">
              <span class="inline-block font-display font-black text-3xl sm:text-4xl md:text-5xl text-[#FFE500] uppercase tracking-tight">
                ENTRE NO GRUPO VIP AGORA.
              </span>
            </div>

            <p class="text-sm sm:text-base text-neutral-300 max-w-xl mx-auto mb-8 font-medium">
              Receba primeiro as ofertas, informações e avisos do Feirão CASE TECH.
            </p>

            <div class="max-w-md mx-auto">
              <a
                href="https://chat.whatsapp.com/BjGU7YarD8U8N1M6V9FnYG"
                target="_blank"
                rel="noopener noreferrer"
                class="w-full py-4 sm:py-5 px-6 sm:px-8 bg-[#FFE500] hover:bg-[#E6CE00] text-black font-display font-black text-lg sm:text-xl uppercase tracking-wider rounded-full flex items-center justify-center gap-3 transition-transform duration-150 active:scale-95 shadow-[0_4px_30px_rgba(255,229,0,0.45)] text-center"
              >
                <span>🔥 QUERO ENTRAR NO GRUPO VIP</span>
              </a>
            </div>

            <div class="mt-5 flex items-center justify-center gap-2 text-xs sm:text-sm font-black uppercase tracking-widest text-neutral-400">
              <span class="text-[#FFE500]">18, 19 E 20 DE DEZEMBRO</span>
              <span>·</span>
              <span>ACESSO DIRETO AO WHATSAPP</span>
            </div>
          </div>

        </div>
      </section>
    </main>

    <!-- Quiet Footer -->
    <footer class="bg-[#050505] border-t border-[#1C1C1C] py-8 px-4 text-center">
      <div class="max-w-4xl mx-auto space-y-3">
        <div class="flex items-center justify-center gap-2">
          <div class="inline-flex items-center justify-center bg-[#FFE500] text-black px-4 py-1 rounded-full border-2 border-black font-display font-black tracking-widest text-xs uppercase">
            CASE TECH
          </div>
        </div>
        <p class="text-xs text-neutral-500 max-w-md mx-auto leading-relaxed">
          Feirão de Celulares CASE TECH — 18, 19 e 20 de Dezembro. Atendimento 100% presencial por ordem de chegada. Ofertas válidas enquanto durarem os estoques. Imagens meramente ilustrativas.
        </p>
        <div class="pt-2 text-[11px] text-neutral-600">
          <span>© 2026 CASE TECH · Todos os direitos reservados.</span>
        </div>
      </div>
    </footer>

    <!-- Botão Flutuante Mobile -->
    <div class="fixed bottom-0 left-0 right-0 z-50 md:hidden bg-[#0A0A0A]/95 backdrop-blur-lg border-t border-[#FFE500]/40 p-2.5 px-4 shadow-[0_-5px_25px_rgba(0,0,0,0.85)]">
      <a
        href="https://chat.whatsapp.com/BjGU7YarD8U8N1M6V9FnYG"
        target="_blank"
        rel="noopener noreferrer"
        class="w-full py-3.5 px-4 bg-[#FFE500] active:bg-[#E6CE00] text-black font-display font-black text-sm uppercase tracking-wider flex items-center justify-center gap-2 rounded-full shadow-[0_0_20px_rgba(255,229,0,0.4)] text-center"
        style="min-height: 48px;"
      >
        <span>🔥 ENTRAR NO GRUPO VIP</span>
        <span class="font-bold">→</span>
      </a>
    </div>

    <script>
    document.addEventListener('DOMContentLoaded', function () {{
      // Seleciona todos os links que apontam para o novo grupo do WhatsApp
      var linksWhats = document.querySelectorAll('a[href*="chat.whatsapp.com/BjGU7YarD8U8N1M6V9FnYG"]');

      linksWhats.forEach(function (link) {{
        link.addEventListener('click', function (e) {{
          e.preventDefault();
          var destino = link.href;

          // Dispara o evento de Lead
          fbq('track', 'Lead');

          // Aguarda 300ms antes de redirecionar
          setTimeout(function () {{
            window.location.href = destino;
          }}, 300);
        }});
      }});
    }});
    </script>
  </body>
</html>
"""

os.makedirs('hospedagem', exist_ok=True)
with open('hospedagem/index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

with open('dist/index-hospedagem.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Hospedagem HTML generated successfully! Size:", len(html_content))
