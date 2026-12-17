(function(wp){
  var el = wp.element.createElement;
  var InspectorControls = wp.blockEditor.InspectorControls;
  var PanelBody = wp.components.PanelBody;
  var TextControl = wp.components.TextControl;
  wp.blocks.registerBlockType('mn/contact-form', {
    edit: function(props){
      return el(wp.element.Fragment, {},
        el(InspectorControls, {},
          el(PanelBody, { title: 'הגדרות טופס' },
            el(TextControl, { label: 'כותרת טופס', value: props.attributes.heading || '', onChange: function(v){ props.setAttributes({ heading: v }); } }),
            el(TextControl, { label: 'טקסט כפתור שליחה', value: props.attributes.submitLabel || '', onChange: function(v){ props.setAttributes({ submitLabel: v }); } })
          )
        ),
        el('div', { className: 'mn-editor-box' }, 'טופס פנייה והצעת מחיר מאובטח (תיקון 13) — ' + (props.attributes.heading || 'מרקט נט'))
      );
    },
    save: function(){ return null; }
  });
})(window.wp);
