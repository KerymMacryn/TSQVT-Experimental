#include "TFile.h"
#include "TTree.h"
#include <cmath>
#include <cstdio>

void mono_photon_analysis() {
  // ROOT macro skeleton for mono-photon selection
  // Usage: root -l -q mono_photon_analysis.C

  TFile *f = TFile::Open("events.root");
  if (!f || f->IsZombie()) { std::printf("Could not open events.root\n"); return; }
  TTree *t = (TTree*)f->Get("Events");
  if (!t) { std::printf("No TTree named 'Events' found.\n"); return; }

  float photon_pt, photon_eta, met;
  t->SetBranchAddress("photon_pt", &photon_pt);
  t->SetBranchAddress("photon_eta", &photon_eta);
  t->SetBranchAddress("met", &met);

  Long64_t n = t->GetEntries();
  Long64_t pass = 0;
  for (Long64_t i = 0; i < n; ++i) {
    t->GetEntry(i);
    if (photon_pt > 150.0 && std::fabs(photon_eta) < 2.4 && met > 200.0) pass++;
  }
  std::printf("Selected events: %lld / %lld\n", pass, n);
}
