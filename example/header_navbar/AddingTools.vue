<script lang="ts">
import { OnClickOutside } from '@vueuse/components';
import { mapActions } from 'pinia';

import { useModalStore } from '@/modules/modal/store';
import { useWordDetailStore } from '@/modules/vocabulary/store';

export default {
  components: {
    OnClickOutside,
  },
  props: {
    handleClose: {
      type: Function,
      required: true,
    },
  },
  methods: {
    ...mapActions(useModalStore, [
      'openNewWordForm',
      'openNewWordsMultipleForm',
      'openNewCollectionForm',
      'openNewTranslationForm',
      'openNewImageForm',
      'openNewDefinitionForm',
      'openNewExampleForm',
      'openAddLanguagesForm',
    ]),
    ...mapActions(useWordDetailStore, [
      'resetNewWordData',
      'resetNewWordsMultipleData',
    ]),
  }
};
</script>

<template>
  <OnClickOutside @trigger.stop="() => handleClose()" class="click-wrapper2">
    <div class="adding-tools">
      <button
        @click="() => {
          resetNewWordData();
          openNewWordForm();
          handleClose();
        }"
        class="adding-tools__button"
      >
        <p>{{ $t('addNew.word') }}</p>
      </button>

      <button
        @click="() => {
          resetNewWordData();
          resetNewWordsMultipleData();
          openNewWordsMultipleForm();
          handleClose();
        }"
        class="adding-tools__button"
      >
        <p>{{ $t('addNew.severalWords') }}</p>
      </button>

      <button
        @click="() => {
          openNewCollectionForm($root);
          handleClose();
        }"
        class="adding-tools__button"
      >
        <p>{{ $t('addNew.collection') }}</p>
      </button>

      <button
        @click="() => {
          openNewTranslationForm($root)
          handleClose();
        }"
        class="adding-tools__button"
      >
        <p>{{ $t('addNew.translation') }}</p>
      </button>

      <button
        @click="() => {
          openNewImageForm($root);
          handleClose();
        }"
        class="adding-tools__button"
      >
        <p>{{ $t('addNew.association') }}</p>
      </button>

      <button
        @click="() => {
          openNewDefinitionForm($root);
          handleClose();
        }"
        class="adding-tools__button"
      >
        <p>{{ $t('addNew.definition') }}</p>
      </button>

      <button
        @click="() => {
          openNewExampleForm($root);
          handleClose();
        }"
        class="adding-tools__button"
      >
        <p>{{ $t('addNew.example') }}</p>
      </button>

      <button
        @click="() => {
          openAddLanguagesForm($root);
          handleClose();
        }"
        class="adding-tools__button"
      >
        <p>{{ $t('addNew.learningLanguage') }}</p>
      </button>
    </div>
  </OnClickOutside>
</template>

<style lang="scss" scoped>
.adding-tools {
  @include dropdown-list;
  top: calc(100% + 1.6rem);
  position: relative;
  max-height: 43.2rem;
  overflow: auto;
  @include scroll;

  .adding-tools__button {
    @include dropdown-list-item;
  }
}

.click-wrapper2:has(> .adding-tools) {
  position: absolute;
  z-index: 2;
  top: 120%;
  right: -10rem;
}
</style>
