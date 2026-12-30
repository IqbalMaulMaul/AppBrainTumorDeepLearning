%% jichi.cls
%% JICHI Latex Version 
%% Version: 1.0 (2026 Professional Update)

\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{jichi}[2026/01/16 v22.0 T&F Style Standard]

% --- 1. BASE CLASS ---
\LoadClass[10pt,a4paper,twoside]{article}

% --- 2. CORE PACKAGES ---
\RequirePackage[utf8]{inputenc}
\RequirePackage[T1]{fontenc}
\RequirePackage{libertinus}
\RequirePackage[scaled=0.90]{helvet}
\RequirePackage{microtype}
\RequirePackage{xcolor}
\RequirePackage{graphicx}
\usepackage{float}
\RequirePackage{booktabs}
\RequirePackage{lastpage}
\RequirePackage{caption}
\RequirePackage{etoolbox}
\RequirePackage[ruled,vlined,linesnumbered]{algorithm2e}
\SetKwInput{KwInput}{Input}
\SetKwInput{KwOutput}{Output}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{amsfonts}
\usepackage{booktabs}
% \usepackage{algorithm}
\usepackage{algpseudocode} 
\usepackage{algorithmicx} 
\usepackage{pdflscape}

% --- 3. COLORS ---
\definecolor{tf_blue}{RGB}{0, 84, 159}
\definecolor{darkgray}{RGB}{50, 50, 50}

% --- 4. GEOMETRY (T&F Standard) ---
\RequirePackage{geometry}
\geometry{
    inner=2.8cm, outer=2.8cm, top=3cm, bottom=3cm,
    headheight=25pt, footskip=1.5cm
}

% --- 5. CITATION & LINKS ---
\RequirePackage[numbers,sort&compress]{natbib}
\bibliographystyle{vancouver}
\RequirePackage{hyperref}
\hypersetup{colorlinks=true,allcolors=tf_blue}

% --- 6. METADATA ENGINE ---
\def\@articletype{Research Article}
\def\@jvol{1} \def\@jno{1} \def\@jyear{2025} \def\@jmonth{September}
\def\@history{}
\def\@doi{00.0000/jichi.000}
\def\@corres{}
\def\@affiliation{}
\def\@abstract{}
\def\@keywords{}
\def\@authorshort{Author et al.}
\def\@firstpage{1} % Default halaman awal adalah 1

\newcommand{\articletype}[1]{\def\@articletype{\uppercase{#1}}}
\newcommand{\journalmeta}[4]{\def\@jvol{#1} \def\@jno{#2} \def\@jyear{#3} \def\@jmonth{#4}}
\newcommand{\history}[1]{\def\@history{#1}}
\newcommand{\doi}[1]{\def\@doi{#1}}
\newcommand{\corres}[1]{\def\@corres{#1}}
\newcommand{\affiliation}[1]{\def\@affiliation{#1}}
\renewcommand{\abstract}[1]{\def\@abstract{#1}}
\newcommand{\keywords}[1]{\def\@keywords{#1}}
\newcommand{\authorshort}[1]{\def\@authorshort{#1}}

% Perintah baru untuk editor menentukan halaman awal
\newcommand{\startpage}[1]{%
    \def\@firstpage{#1}%
    \setcounter{page}{#1}%
}

\newcommand{\orcid}[1]{\href{https://orcid.org/#1}{\hspace{2pt}\includegraphics[height=8pt]{Figures/logo-orcid.pdf}}}

% --- 7. HEADER & FOOTER (T&F Style) ---
\RequirePackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}

% Header Halaman 2 dst
\fancyhead[LE]{\fontsize{9}{11}\selectfont \thepage \quad \@authorshort}
\fancyhead[RO]{\fontsize{9}{11}\selectfont JOURNAL OF INTELLIGENT COMPUTING AND HEALTH INFORMATICS \quad \thepage}
\renewcommand{\headrulewidth}{0pt}

% Style Halaman Pertama
\fancypagestyle{firstpage}{
    \fancyhf{}
    \fancyhead[L]{%
        \fontsize{8}{10}\selectfont \color{darkgray}
        Journal of Intelligent Computing and Health Informatics | e-ISSN: 2721-9186, p-ISSN: 2715-6923\\
        \@jyear \textbf{(September)}, Vol. \@jvol, No. \@jno, \@firstpage--\pageref{LastPage}, \href{https://doi.org/\@doi}{https://doi.org/\@doi} \\
        Official Site: \href{https://jurnal.unimus.ac.id/index.php/ICHI}{https://jurnal.unimus.ac.id/index.php/ICHI}
    }
    \fancyhead[R]{\includegraphics[height=35pt]{Figures/logo_jichi.png}}
    \fancyfoot[L]{\fontsize{8}{10}\selectfont \copyright\ \@jyear\ The Author(s). Open access under \href{https://creativecommons.org/licenses/by-sa/4.0/}{ CC BY-SA}.}
}

% --- 8. MAKETITLE (Elegant T&F Layout) ---
\renewcommand{\maketitle}{
    \thispagestyle{firstpage}
    \vspace*{1.5cm}
    \begin{flushleft}
        {\fontsize{11}{13}\selectfont\sffamily\bfseries\color{tf_blue} \@articletype}\\[15pt]
        {\fontsize{20}{24}\selectfont\bfseries \@title \par}\\[15pt]
        {\fontsize{12}{14}\selectfont \@author}\\[10pt]
        {\fontsize{9}{11}\selectfont \itshape \@affiliation}\\[8pt]
        {\fontsize{9}{11}\selectfont \textbf{*Correspondence} \@corres}\\[15pt]
        {\fontsize{8}{10}\selectfont \@history}
    \end{flushleft}
    \vspace{10pt}
    \hrule
    \vspace{15pt}
    \noindent\textbf{ABSTRACT}\\[5pt]
    {\fontsize{9.5}{12}\selectfont \@abstract} \par
    \vspace{10pt}
    \noindent\textbf{KEYWORDS}\\[5pt]
    {\fontsize{9.5}{12}\selectfont \@keywords}
    \vspace{15pt}
    \hrule
    \vspace{25pt}
}

% --- 9. SECTIONS ---
\RequirePackage{titlesec}
\titleformat{\section}{\large\bfseries}{\thesection.}{0.5em}{}
\titleformat{\subsection}{\normalsize\bfseries}{\thesubsection.}{0.5em}{}

\captionsetup{labelfont=bf, labelsep=period, font=small}

\endinput